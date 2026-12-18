"""Simulador de retenção: se a equipe só puder contatar X% da base, quem priorizar?

Lê apenas os agregados gerados por `gerar_dados.py` (dados/simulador.csv e dados/resumo.json).
Execução: python app.py  ->  http://127.0.0.1:8050
"""

import json
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

DADOS = Path(__file__).parent / "dados"
TAB = pd.read_csv(DADOS / "simulador.csv")
RESUMO = json.loads((DADOS / "resumo.json").read_text(encoding="utf-8"))

ATUAL = "XGBoost (modelo atual)"
LOGREG = "Regressão logística"
ALEATORIO = "Seleção aleatória (esperado)"
ORDEM = [ATUAL, LOGREG, ALEATORIO]
CORES = {"cancelaram": "#2a6fdb", "nao": "#c9ced6"}
PCT_MIN, PCT_MAX, PCT_INICIAL = 1, 100, 10


def fmt(v, dec=0):
    s = f"{v:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def linhas(pct):
    t = TAB[TAB["pct_contatos"] == pct].set_index("estrategia")
    return t.loc[ORDEM]


def cartoes(pct):
    """Números do modelo atual no limite escolhido."""
    r = linhas(pct).loc[ATUAL]
    return {
        "contatos": int(r["contatos"]),
        "no_grupo": int(round(r["cancelamentos_no_grupo"])),
        "fora": int(round(r["cancelamentos_fora"])),
        "sem_cancelamento": int(round(r["contatos_sem_cancelamento"])),
    }


def figura(pct):
    t = linhas(pct)
    dec = [0 if e != ALEATORIO else 1 for e in t.index]
    fig = go.Figure()
    fig.add_bar(
        y=t.index, x=t["cancelamentos_no_grupo"], orientation="h", name="Cancelaram (observado)",
        marker_color=CORES["cancelaram"],
        text=[fmt(v, d) for v, d in zip(t["cancelamentos_no_grupo"], dec)], textposition="inside",
    )
    fig.add_bar(
        y=t.index, x=t["contatos_sem_cancelamento"], orientation="h", name="Não cancelaram",
        marker_color=CORES["nao"],
        text=[fmt(v, d) for v, d in zip(t["contatos_sem_cancelamento"], dec)], textposition="inside",
    )
    fig.update_layout(
        barmode="stack", height=320, margin=dict(l=10, r=10, t=40, b=40),
        title=f"{fmt(t['contatos'].iloc[0])} contatos ({pct}% da base de validação): quem está no grupo",
        xaxis_title="clientes contatados", yaxis=dict(autorange="reversed"),
        legend=dict(orientation="h", y=-0.25), plot_bgcolor="white",
        font=dict(family="Segoe UI, Arial, sans-serif", size=13),
    )
    fig.update_xaxes(gridcolor="#eee", range=[0, max(t["contatos"].iloc[0] * 1.08, 20)])
    return fig


def cartao(titulo, valor, id_):
    return html.Div([html.Div(titulo, className="t"), html.Div(valor, id=id_, className="v")], className="card")


app = Dash(__name__, title="Simulador de retenção")
c0 = cartoes(PCT_INICIAL)
app.layout = html.Div([
    html.H2("Se a equipe só puder contatar parte da base, quem priorizar?"),
    html.P(
        f"Base: {fmt(RESUMO['validacao'])} clientes de validação, fora da amostra de treino dos modelos, "
        f"com {fmt(RESUMO['cancelamentos_validacao'])} cancelamentos observados "
        f"({fmt(RESUMO['proporcao_churn_validacao'] * 100, 1)}%, a proporção original). "
        "O conjunto de teste do notebook não é usado aqui.", className="sub"),
    html.Label("Limite de contatos (% da base)", htmlFor="limite"),
    dcc.Slider(id="limite", min=PCT_MIN, max=PCT_MAX, step=1, value=PCT_INICIAL,
               marks={p: f"{p}%" for p in (1, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100)},
               tooltip={"placement": "bottom", "always_visible": True}),
    html.H4("Priorizando pelo escore do modelo atual (XGBoost)"),
    html.Div([
        cartao("Clientes selecionados", fmt(c0["contatos"]), "k-contatos"),
        cartao("Cancelamentos no grupo", fmt(c0["no_grupo"]), "k-no-grupo"),
        cartao("Cancelamentos que ficam de fora", fmt(c0["fora"]), "k-fora"),
        cartao("Contatos com quem não cancelou", fmt(c0["sem_cancelamento"]), "k-sem"),
    ], className="cards"),
    dcc.Graph(id="grafico", figure=figura(PCT_INICIAL), config={"displayModeBar": False}),
    html.Ul([
        html.Li("As três estratégias contatam o mesmo número de clientes. Os modelos escolhem os de maior escore; "
                "na seleção aleatória, os valores são o esperado (média), não um sorteio."),
        html.Li("Os escores ordenam os clientes; não são probabilidades calibradas "
                "(os modelos foram treinados com undersampling)."),
        html.Li("Cancelamentos no grupo são cancelamentos identificados na base histórica, não cancelamentos evitados: "
                "o efeito do contato não foi medido."),
        html.Li(f"AUC na validação: XGBoost {fmt(RESUMO['auc_validacao'][ATUAL], 3)}, "
                f"regressão logística {fmt(RESUMO['auc_validacao'][LOGREG], 3)}."),
    ], className="notas"),
], className="pagina")


@app.callback(
    Output("k-contatos", "children"), Output("k-no-grupo", "children"),
    Output("k-fora", "children"), Output("k-sem", "children"), Output("grafico", "figure"),
    Input("limite", "value"),
)
def atualizar(pct):
    pct = PCT_INICIAL if pct is None else int(min(max(pct, PCT_MIN), PCT_MAX))
    c = cartoes(pct)
    return fmt(c["contatos"]), fmt(c["no_grupo"]), fmt(c["fora"]), fmt(c["sem_cancelamento"]), figura(pct)


app.index_string = app.index_string.replace("</head>", """<style>
body{margin:0;background:#f6f7f9;color:#1f2933;font-family:"Segoe UI",Arial,sans-serif}
.pagina{max-width:980px;margin:0 auto;padding:24px}
h2{margin:0 0 6px} .sub{color:#52606d;margin:0 0 20px} label{font-weight:600}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:8px 0 12px}
.card{background:#fff;border:1px solid #e4e7eb;border-radius:8px;padding:12px}
.card .t{font-size:13px;color:#52606d} .card .v{font-size:26px;font-weight:600;margin-top:4px}
.notas{color:#52606d;font-size:13px;line-height:1.5}
</style></head>""")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8050, debug=False)
