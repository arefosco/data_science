"""Gera os dados agregados do simulador de retenção.

Divisão (mesma semente e mesmos parâmetros do notebook `churn_v2_corrigido.ipynb`):
  base (7.043) -> treino 75% / teste 25%, estratificado (random_state=42).
  O TESTE NÃO É USADO AQUI: fica reservado para a avaliação final do notebook.
  treino (5.282) -> treino interno 75% / validação 25%, estratificado (random_state=42).

Os dois modelos são ajustados só no treino interno. O undersampling fica dentro do
pipeline, então só reamostra as dobras de treino. A validação mantém a proporção original
de churn e serve como base do simulador.

Saída (só agregados, nenhuma linha por cliente):
  dados/simulador.csv  -> por limite de contatos (1% a 100%) e por estratégia
  dados/resumo.json    -> tamanhos, proporções, AUC na validação, hiperparâmetros
"""

import json
from pathlib import Path

import numpy as np
import optuna
import pandas as pd
from imblearn.pipeline import Pipeline
from imblearn.under_sampling import RandomUnderSampler
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from xgboost import XGBClassifier

SEED = 42
URL = "https://raw.githubusercontent.com/carlosfab/dsnp2/master/datasets/WA_Fn-UseC_-Telco-Customer-Churn.csv"
SAIDA = Path(__file__).parent / "dados"
NUM = ["tenure", "MonthlyCharges", "TotalCharges"]


def carregar():
    df = pd.read_csv(URL)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.drop(columns="customerID")
    y = (df.pop("Churn") == "Yes").astype(int)
    return df, y


def pipe(clf, cat):
    prep = ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUM),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
    ])
    return Pipeline([("prep", prep), ("rus", RandomUnderSampler(random_state=SEED)), ("clf", clf)])


def ajustar_xgb(X, y, cat, n_trials=40):
    """Optuna com o mesmo espaço de busca do notebook, só no treino interno."""
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)

    def objetivo(trial):
        clf = XGBClassifier(
            n_estimators=trial.suggest_int("n_estimators", 100, 600),
            learning_rate=trial.suggest_float("learning_rate", 0.01, 0.3, log=True),
            max_depth=trial.suggest_int("max_depth", 2, 6),
            subsample=trial.suggest_float("subsample", 0.5, 1.0),
            colsample_bytree=trial.suggest_float("colsample_bytree", 0.5, 1.0),
            min_child_weight=trial.suggest_int("min_child_weight", 1, 10),
            random_state=SEED, n_jobs=-1,
        )
        return cross_validate(pipe(clf, cat), X, y, cv=cv, scoring="roc_auc")["test_score"].mean()

    optuna.logging.set_verbosity(optuna.logging.WARNING)
    estudo = optuna.create_study(direction="maximize", sampler=optuna.samplers.TPESampler(seed=SEED))
    estudo.optimize(objetivo, n_trials=n_trials)
    return estudo.best_params, estudo.best_value


def capturados(y_val, escore, n_contatos):
    """Cancelamentos observados entre os n_contatos clientes de maior escore."""
    ordem = np.argsort(-escore, kind="stable")
    acum = np.concatenate([[0], np.cumsum(y_val[ordem])])
    return acum[n_contatos]


def tabela(y_val, escores):
    n = len(y_val)
    total = int(y_val.sum())
    prev = total / n
    linhas = []
    for pct in range(1, 101):
        k = int(round(n * pct / 100))
        for nome, esc in escores.items():
            dentro = float(capturados(y_val, esc, k))
            linhas.append((pct, k, nome, dentro))
        linhas.append((pct, k, "Seleção aleatória (esperado)", k * prev))
    t = pd.DataFrame(linhas, columns=["pct_contatos", "contatos", "estrategia", "cancelamentos_no_grupo"])
    t["cancelamentos_fora"] = total - t["cancelamentos_no_grupo"]
    t["contatos_sem_cancelamento"] = t["contatos"] - t["cancelamentos_no_grupo"]
    return t


def main():
    X, y = carregar()
    cat = [c for c in X.columns if c not in NUM]
    X_tr, _X_te, y_tr, _y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=SEED)
    del _X_te, _y_te  # teste reservado: não entra em nenhuma etapa do simulador
    X_in, X_val, y_in, y_val = train_test_split(X_tr, y_tr, test_size=0.25, stratify=y_tr, random_state=SEED)

    params, auc_cv = ajustar_xgb(X_in, y_in, cat)
    xgb = pipe(XGBClassifier(**params, random_state=SEED, n_jobs=-1), cat).fit(X_in, y_in)
    logreg = pipe(LogisticRegression(max_iter=1000), cat).fit(X_in, y_in)

    yv = y_val.to_numpy()
    escores = {
        "XGBoost (modelo atual)": xgb.predict_proba(X_val)[:, 1],
        "Regressão logística": logreg.predict_proba(X_val)[:, 1],
    }
    SAIDA.mkdir(exist_ok=True)
    tabela(yv, escores).to_csv(SAIDA / "simulador.csv", index=False, float_format="%.4f")

    resumo = {
        "fonte": "IBM Telco Customer Churn (mesma URL do notebook)",
        "semente": SEED,
        "base_total": int(len(y)),
        "teste_reservado_nao_usado": int(len(y) - len(y_tr)),
        "treino_interno": int(len(y_in)),
        "validacao": int(len(y_val)),
        "cancelamentos_validacao": int(yv.sum()),
        "proporcao_churn_base": round(float(y.mean()), 4),
        "proporcao_churn_treino_interno": round(float(y_in.mean()), 4),
        "proporcao_churn_validacao": round(float(yv.mean()), 4),
        "auc_validacao": {k: round(float(roc_auc_score(yv, v)), 4) for k, v in escores.items()},
        "xgb_auc_cv_treino_interno": round(float(auc_cv), 4),
        "xgb_hiperparametros": params,
        "optuna_tentativas": 40,
    }
    (SAIDA / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resumo, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
