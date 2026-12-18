# Simulador de retenção (churn v2)

**Pergunta:** se a equipe só puder contatar 10% da base, quem priorizar?

Página em Python (Plotly + Dash) do estudo [`churn_v2_corrigido.ipynb`](../churn_v2_corrigido.ipynb). O controle começa em 10% e vai de 1% a 100% da base. Para o limite escolhido, a página mostra:
- quantos clientes seriam selecionados;
- quantos cancelamentos observados estão no grupo;
- quantos ficam de fora;
- quantos contatos seriam com clientes que não cancelaram.

Um gráfico compara o modelo atual (XGBoost), a regressão logística e o resultado esperado de uma seleção aleatória, na mesma base e com o mesmo número de contatos.

![Simulador com limite de 10%](captura.png)

## Dados e divisão
Os dados são o IBM Telco Customer Churn (7.043 clientes), da mesma fonte e com a mesma limpeza do notebook.

| Conjunto | Clientes | Churn | Uso |
|---|---|---|---|
| Teste | 1.761 | 26,5% | **Não é usado aqui.** É o mesmo teste do notebook (25%, estratificado, `random_state=42`), reservado para a avaliação final. |
| Treino interno | 3.961 | 26,5% | Ajuste dos dois modelos. O Optuna roda com validação cruzada só aqui. |
| Validação | 1.321 | 26,6% | Base do simulador. Fica fora do treino, com a proporção original de churn. |

A validação é 25% do treino do notebook, separada de forma estratificada com a mesma semente. O undersampling fica dentro do pipeline, então só reamostra os dados de treino. O teste não entrou em nenhuma escolha deste simulador: nem modelo, nem hiperparâmetros, nem limite de contatos. O simulador não usa corte de probabilidade; ele ordena os clientes pelo escore e contata os primeiros.

Na validação, a AUC é 0,859 para o XGBoost e 0,857 para a regressão logística. Com 10% da base (132 contatos), os dois modelos põem 104 cancelamentos no grupo; a seleção aleatória poria 35,1, em média.

## Limitações
- **Decisões anteriores:** a escolha do XGBoost como "modelo atual" e o espaço de busca do Optuna vêm do notebook. Lá, foram decididos por validação cruzada no treino inteiro, que inclui as linhas desta validação. Os hiperparâmetros foram reajustados só no treino interno, mas a escolha do tipo de modelo pode ter um viés otimista pequeno nesta validação.
- **Os escores não são probabilidades.** Os modelos foram treinados com undersampling e não foram calibrados. Os escores servem só para ordenar os clientes.
- **Identificar não é evitar.** "Cancelamentos no grupo" são cancelamentos que já aconteceram na base histórica. O efeito de um contato de retenção não foi medido.
- **Base pequena:** são 1.321 clientes. Não testei se as diferenças de poucos cancelamentos entre os modelos são estatisticamente significativas.
- **Uma base só:** é um único dataset público, sem dimensão temporal, como no notebook.
- **Só agregados:** a página não mostra nenhum cliente individual. `dados/simulador.csv` tem uma linha por limite de contatos e por estratégia.

## Como executar
Requer Python 3.12 ou superior.

```bash
cd estudos/churn_simulador
python -m venv .venv
# Windows: .venv\Scripts\activate · Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python gerar_dados.py   # baixa os dados, ajusta os modelos e grava dados/simulador.csv e dados/resumo.json (cerca de 1 min)
python app.py           # abre em http://127.0.0.1:8050
python -m pytest -q     # testes
```

Os arquivos em `dados/` já estão versionados. Só é preciso rodar `gerar_dados.py` para refazer os números.

## Testes (`test_app.py`)
- A divisão bate com a do notebook: o teste tem 1.761 clientes, e a proporção de churn da validação fica a menos de 0,5 ponto da base.
- O CSV só tem colunas agregadas.
- As contas fecham em todas as 300 linhas: no grupo mais fora dá o total; no grupo mais sem cancelamento dá o nº de contatos.
- Na seleção aleatória, o valor é o nº de contatos vezes a proporção de churn.
- Nos extremos (1% e 100%) e no valor inicial (10%), o nº de contatos e as somas batem. Em 100%, nenhum cancelamento fica de fora.
- O callback muda os números e o gráfico com o controle e limita valores fora da faixa.
- O servidor responde e o callback funciona por HTTP.
