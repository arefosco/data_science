<p align="center"><img src="banner.png" alt="Banner"></p>

# André Refosco — Ciência de dados e IA aplicada a negócios | ML, LLMs e dashboards

🇧🇷 Português · [🇺🇸 English](README.en.md)

Transformo dados operacionais em decisão: extraio, organizo e analiso dados de negócio com **SQL e Python**, entrego painéis de **BI** e construo ferramentas com **LLMs** (busca semântica, agentes e automações) que resolvem problemas reais de empresas. Venho de gestão de projetos e métodos ágeis (CSM®), o que me ajuda a ligar a análise ao resultado de negócio.

---

## Casos em destaque

| Caso | Problema de negócio | Stack | Link |
|---|---|---|---|
| **Varejo Olist (SQL + Looker Studio)** | Onde um marketplace perde receita e satisfação: 100 mil pedidos em PostgreSQL (Docker), esquema estrela, 10 consultas analíticas e dashboard. Atraso de 4+ dias derruba a nota de 4,3 para 2,1; 30% dos vendedores concentram 54% dos atrasos; recompra de 3%. | PostgreSQL, Docker, SQL, Looker Studio | [varejo-sql-dashboard](https://github.com/arefosco/varejo-sql-dashboard) |
| **NF Analytics** | Empresa sem visão consolidada de faturamento e clientes. O pipeline lê notas fiscais (XML/PDF), agrega por cliente, mês e ano e publica um painel com faturamento, concentração de receita e clientes que pararam de comprar (oportunidades de reativação). | Python, ETL, JSON, HTML/JS, Vercel | [Case (dados fictícios)](cases/nf-analytics/README.md) |
| **Normas RAG** | Engenheiros perdiam tempo procurando itens em centenas de normas técnicas em PDF. Índice de busca por item (SQLite FTS5) com servidor MCP, para que agentes de IA consultem e citem normas: 280 documentos, ~32 mil trechos indexados, com avaliação de acerto nos 5 primeiros resultados. | Python, SQLite FTS5, PyMuPDF, MCP, LLMs | [normas-rag](https://github.com/arefosco/normas-rag) |
| **Time de agentes de IA para projetos BIM** | Coordenação de disciplinas de engenharia (arquitetura, estrutura, MEP, HVAC, incêndio). Time de 9 agentes de LLM com papéis definidos (gerente de projeto, gerente BIM, revisor etc.), portões de aprovação e consulta às normas via Normas RAG. | LLMs, agentes, MCP | [bim-ai-agents](https://github.com/arefosco/bim-ai-agents) |
| **Uniform Insights** | Fabricante de uniformes decidia cores, tecidos e modelagens por intuição. App de inteligência de tendências **planejado em 5 fases e 21 sprints** (especificação, backlog e plano publicados) e executado sprint a sprint com agente de IA, com quadro planejado × executado. | Next.js, Prisma, PostgreSQL, agentes de IA, Scrum | [uniform-trends-insights](https://github.com/arefosco/uniform-trends-insights) |
| **Desmatamento em Terra Indígena (visão computacional)** | Monitorar perda de vegetação (indício de garimpo ilegal) com dados públicos. Landsat 8 via Google Earth Engine, NDVI e segmentação com Otsu (OpenCV) no limite oficial da FUNAI, validado com o MapBiomas: perda de 1,3 a 1,8 p.p. de floresta de 2013 a 2023 na TI Igarapé Lage (RO), acelerando em 2023 e concentrada nas bordas. | Python, Earth Engine, GDAL, OpenCV | [Case](cases/desmatamento-terra-indigena/README.md) |
| **Pokémon TCG Price Analyzer** | Identificar oportunidades de arbitragem comparando preços de cartas entre TCGplayer (EUA), Cardmarket (Europa) e o mercado brasileiro. | TypeScript, Next.js, Prisma | [pokemon-tcg-price-analyzer](https://github.com/arefosco/pokemon-tcg-price-analyzer) |
| **Airbnb Milão** | Análise exploratória de preços e ofertas do Airbnb em Milão para entender o que faz o preço da diária variar. | Python, pandas | [airbnb_data_analysis_milan](https://github.com/arefosco/airbnb_data_analysis_milan) |
| **Panorama COVID-19 no Brasil** | Análise de dados públicos da pandemia no Brasil (casos, óbitos e evolução). | Python, pandas | [panorama-covid-19-brasil](https://github.com/arefosco/panorama-covid-19-brasil) |

## Stack

- **Dados:** SQL (SQLite, DuckDB, PostgreSQL), Python (pandas, scikit-learn, PyCaret)
- **BI:** Looker Studio, Power BI, painéis web
- **IA:** LLMs, RAG e busca textual, agentes, MCP, visão computacional (OpenCV)
- **Engenharia:** FastAPI, Git, Docker

## Estudos

Notebooks de cursos e estudos de 2022 e 2023 ficam em [`estudos/`](estudos/). Em dezembro de 2026 eles passaram por uma revisão de método: dois foram corrigidos e reexecutados, um ganhou um aviso e dois foram arquivados.

- [Churn em telecomunicações, **versão corrigida**](estudos/churn_v2_corrigido.ipynb): pipeline com undersampling dentro da validação cruzada e Optuna só no treino. No teste: ROC AUC 0,852 e recall 0,807. O [original de 2022](<estudos/Projeto_Churn_Prediction_para_uma_empresa_de_Telecomunicações.ipynb>) tinha vazamento de dados no tuning.
- [Câncer de mama, **versão corrigida**](estudos/cancer_mama_v2_corrigido.ipynb): validação cruzada estratificada, com foco no recall de malignos. No teste: recall 0,925 e ROC AUC 0,996. O [original](estudos/meu_projeto-machine-learning-detec-cancer-mama.ipynb) usava a coluna `id` como variável.
- [Titanic: classificação de sobreviventes](<estudos/meu_projeto-titanic/Meu_Projeto-titanic.ipynb>): estudo de aprendizado. A acurácia foi medida no treino (há um aviso no notebook).
- [Índices de suicídio no Brasil (Setembro Amarelo)](<estudos/meu_projeto-setembro-amarelo.ipynb>)
- [Gráfico waffle em Python](<estudos/meu_projeto-grafico-waffle-em-python.ipynb>)
- [Airbnb Milão (notebook original)](<estudos/airbnb_data_analysis_milan.ipynb>)
- [Estatística, partes 1 e 2 (Alura)](estudos/Alura/)

Arquivados por estarem incompletos ou com erro de método: [`estudos/arquivo/`](estudos/arquivo/) (classificação com PyCaret e risco de crédito).

## Contato

- LinkedIn: [linkedin.com/in/andrerefosco](https://www.linkedin.com/in/andrerefosco/)
- GitHub: [github.com/arefosco](https://github.com/arefosco)
