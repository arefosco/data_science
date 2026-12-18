# Simulador de retenção (churn v2)

**Pergunta:** se a equipe só puder contatar 10% da base, quem priorizar?

Esta é uma página em Python (Plotly + Dash) que complementa o estudo [`churn_v2_corrigido.ipynb`](../churn_v2_corrigido.ipynb). Ela ordena os clientes pelo escore de risco e simula uma lista de contatos de retenção com tamanho limitado. O controle começa em 10% e vai de 1% a 100% da base. Para o limite escolhido, a página mostra quatro números do modelo atual:

| Cartão | O que é |
|---|---|
| Clientes selecionados | tamanho da lista de contatos |
| Cancelamentos no grupo | clientes da lista que cancelaram na base histórica |
| Cancelamentos que ficam de fora | cancelamentos que a lista não alcança |
| Contatos com quem não cancelou | contatos feitos com clientes que não cancelaram |

O gráfico compara, com o mesmo número de contatos e na mesma base, o modelo atual (XGBoost), uma regressão logística e o resultado esperado de uma seleção aleatória.

![Simulador com limite de 10%](captura.png)

## Leitura dos resultados
A base do simulador tem 1.321 clientes e 351 cancelamentos (26,6%). A tabela mostra quatro limites. "Cancelamentos alcançados" é a fração dos 351 que fica dentro da lista. "Acerto da lista" é a fração dos contatos com clientes que cancelaram.

| Limite | Contatos | XGBoost: no grupo | Regressão logística: no grupo | Aleatório (esperado) | Cancelamentos alcançados (XGBoost) | Acerto da lista (XGBoost) |
|---|---|---|---|---|---|---|
| 1% | 13 | 13 | 13 | 3,5 | 3,7% | 100% |
| **10%** | **132** | **104** | **104** | **35,1** | **29,6%** | **78,8%** |
| 30% | 396 | 238 | 241 | 105,2 | 67,8% | 60,1% |
| 100% | 1.321 | 351 | 351 | 351 | 100% | 26,6% |

**10%, a pergunta do estudo** (captura acima). Com 132 contatos, o XGBoost põe 104 cancelamentos na lista, cerca de 3 vezes o esperado de uma seleção aleatória (35,1). Dos 132 contatos, 28 são com clientes que não cancelaram. Outros 247 cancelamentos ficam de fora. A regressão logística chega exatamente aos mesmos números.

**1%: a lista mais curta.** Os 13 clientes de maior escore cancelaram, nos dois modelos. A lista não desperdiça contatos, mas alcança só 3,7% dos cancelamentos: 338 ficam de fora.

![Simulador com limite de 1%](img/simulador-001.png)

**30%: mais alcance, menos acerto.** Com 396 contatos, a lista alcança cerca de dois terços dos cancelamentos (238 com o XGBoost e 241 com a regressão logística), mas 158 contatos são com quem não cancelou. A seleção aleatória poria 105,2 cancelamentos na lista. O ganho por contato cai: os 264 contatos acrescentados entre 10% e 30% somam 134 cancelamentos (51%), contra 78,8% de acerto nos primeiros 132.

![Simulador com limite de 30%](img/simulador-030.png)

**100%: sem priorização.** Contatar todos alcança os 351 cancelamentos, mas 970 dos 1.321 contatos são com quem não cancelou. As três estratégias empatam, porque não há escolha a fazer.

![Simulador com limite de 100%](img/simulador-100.png)

**Para a decisão:** em toda a faixa, os dois modelos ficam muito próximos: a diferença máxima é de 6 cancelamentos, a favor de um ou de outro conforme o limite. A regressão logística, mais simples de explicar, entrega o mesmo resultado nesta base. O limite certo depende do custo de um contato e do valor de reter um cliente, que não estão nos dados. Além disso, cancelamento na lista não quer dizer cancelamento evitado (veja as limitações).

## Dados e divisão
Os dados são do IBM Telco Customer Churn (7.043 clientes), da mesma fonte e com a mesma limpeza do notebook.

| Conjunto | Clientes | Churn | Uso |
|---|---|---|---|
| Teste | 1.761 | 26,5% | **Não é usado aqui.** É o mesmo teste do notebook (25%, estratificado, `random_state=42`), reservado para a avaliação final. |
| Treino interno | 3.961 | 26,5% | Ajuste dos dois modelos. O Optuna (40 tentativas, mesmo espaço de busca do notebook) roda com validação cruzada só aqui. |
| Validação | 1.321 | 26,6% | Base do simulador. Fica fora do treino e mantém a proporção original de churn. |

A validação é 25% do treino do notebook, separada de forma estratificada com a mesma semente. O undersampling fica dentro do pipeline, então só reamostra os dados de treino. O teste não entrou em nenhuma escolha deste simulador: nem modelo, nem hiperparâmetros, nem limite de contatos. O simulador também não usa corte de probabilidade: ele ordena os clientes pelo escore e contata os primeiros. Na seleção aleatória, o valor mostrado é o esperado, isto é, o nº de contatos vezes a proporção de churn, e não um sorteio.

Na validação, a AUC é 0,859 para o XGBoost e 0,857 para a regressão logística.

## Limitações
- **Decisões anteriores:** a escolha do XGBoost como "modelo atual" e o espaço de busca do Optuna vêm do notebook, que os decidiu por validação cruzada no treino inteiro, incluindo as linhas desta validação. Os hiperparâmetros foram reajustados só no treino interno, mas a escolha do tipo de modelo pode ter um viés otimista pequeno nesta validação.
- **Os escores não são probabilidades.** Os modelos foram treinados com undersampling e não foram calibrados. Os escores servem só para ordenar os clientes.
- **Identificar não é evitar.** "Cancelamentos no grupo" são cancelamentos que já aconteceram na base histórica. O efeito de um contato de retenção não foi medido.
- **Base pequena:** são 1.321 clientes. Não testei se as diferenças de poucos cancelamentos entre os modelos são estatisticamente significativas.
- **Uma base só:** é um único dataset público, sem dimensão temporal, como no notebook.
- **Só agregados:** a página não mostra nenhum cliente individual. O arquivo `dados/simulador.csv` tem uma linha por limite de contatos e por estratégia.

## Arquivos
| Arquivo | Conteúdo |
|---|---|
| `gerar_dados.py` | baixa os dados, refaz a divisão, ajusta os modelos e grava os agregados |
| `dados/simulador.csv` | contatos, cancelamentos no grupo e fora, e contatos sem cancelamento, para cada limite (1% a 100%) e estratégia |
| `dados/resumo.json` | tamanhos e proporções da divisão, AUC na validação e hiperparâmetros do XGBoost |
| `app.py` | página Dash |
| `test_app.py` | testes |
| `requirements.txt` | dependências, com as mesmas versões do notebook |
| `captura.png`, `img/` | capturas da página com limites de 10%, 1%, 30% e 100% |

## Como executar
Requer Python 3.12 ou superior. Os comandos partem da raiz do repositório `data_science`.

```bash
cd estudos/churn_simulador
python -m venv .venv
# Windows: .venv\Scripts\activate · Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python gerar_dados.py   # opcional: refaz dados/ (menos de 1 min)
python app.py           # abre em http://127.0.0.1:8050
python -m pytest -q     # testes
```

Os arquivos em `dados/` já estão versionados, então `app.py` funciona sem rodar `gerar_dados.py`.

## Testes (`test_app.py`)
- A divisão bate com a do notebook: o teste tem 1.761 clientes, e a proporção de churn da validação fica a menos de 0,5 ponto percentual da base.
- O CSV só tem colunas agregadas.
- As contas fecham nas 300 linhas: cancelamentos no grupo mais os de fora dão o total; no grupo mais contatos sem cancelamento dão o nº de contatos.
- Na seleção aleatória, o valor é o nº de contatos vezes a proporção de churn.
- Nos extremos (1% e 100%) e no valor inicial (10%), o nº de contatos e as somas batem. Em 100%, nenhum cancelamento fica de fora.
- O callback muda os números e o gráfico com o controle e limita valores fora da faixa.
- O servidor responde e o callback funciona por HTTP.

As capturas foram feitas com o app rodando localmente: movi o controle pelo teclado e conferi os cartões em cada limite antes de salvar a imagem.
