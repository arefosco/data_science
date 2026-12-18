<p align="center"><img src="banner.png" alt="Banner"></p>

# André Refosco — Ciência de dados e IA aplicada a negócios | ML, LLMs e dashboards

🇧🇷 Português · [🇺🇸 English](README.en.md)

Transformo dados operacionais em decisão: extraio, organizo e analiso dados de negócio com **SQL e Python**, entrego painéis de **BI** e construo ferramentas com **LLMs** (busca semântica, agentes e automações) que resolvem problemas reais de empresas. Venho de gestão de projetos e métodos ágeis (CSM®), o que me ajuda a ligar a análise ao resultado de negócio.

---

## Casos em destaque

| Caso | Problema de negócio | Stack | Resultado verificado | Link |
|---|---|---|---|---|
| **Varejo Olist (SQL + Looker Studio)** | Onde um marketplace perde receita e satisfação | PostgreSQL, Docker, SQL (CTEs, window functions, cohort), Looker Studio | Em 100 mil pedidos, atraso de 4 a 7 dias derruba a nota média de 4,31 para 2,10; os 30% piores vendedores respondem por 53,9% dos atrasos; só 3,04% dos clientes recompram | [varejo-sql-dashboard](https://github.com/arefosco/varejo-sql-dashboard) · [dashboard](https://datastudio.google.com/reporting/a7215b0d-a048-4788-b02a-f96e7cac442b) |
| **Normas RAG** | Engenheiros perdem tempo procurando itens em centenas de normas técnicas em PDF | Python, SQLite FTS5, PyMuPDF, OCRmyPDF, MCP, Docker, CI | Acervo real de 263 PDFs (27.637 trechos) em container; em 37 perguntas com resposta conhecida, a norma e o item certos aparecem nos 5 primeiros em 31 (84%), MRR@10 0,716 | [normas-rag](https://github.com/arefosco/normas-rag) |
| **Time de agentes de IA para projetos BIM** | Coordenar disciplinas de engenharia (arquitetura, estrutura, MEP, HVAC, incêndio) | LLMs, Claude Code, MCP, IFC | 9 agentes com papéis e portões P0–P6; case piloto de residência em Toledo-PR do briefing ao anteprojeto (taxa de ocupação 44,4%, permeabilidade 47,3%) com [modelo 3D interativo](https://arefosco.github.io/bim-ai-agents/) | [bim-ai-agents](https://github.com/arefosco/bim-ai-agents) |
| **Desmatamento em Terra Indígena (visão computacional)** | Monitorar perda de vegetação, indício de garimpo ilegal, com dados públicos | Python, Earth Engine, GDAL, OpenCV | TI Igarapé Lage (RO), 2013–2023: vegetação densa −1,30 p.p. (≈ 1.400 ha) por NDVI + Otsu, validada com o MapBiomas (floresta −1,81 p.p.) | [Case](cases/desmatamento-terra-indigena/README.md) |
| **Uniform Insights** | Fabricante de uniformes decidia cores, tecidos e modelagens por intuição | Next.js, Prisma, PostgreSQL, agentes de IA, Scrum | Planejado em 5 fases e 21 sprints; 18 sprints entregues (≈ 86%) e publicadas em 22/01/2026, com cortes explícitos no quadro planejado × executado | [uniform-trends-insights](https://github.com/arefosco/uniform-trends-insights) |
| **Pokémon TCG Price Analyzer** | Achar arbitragem de preços de cartas entre EUA, Europa e Brasil | TypeScript, Next.js, Prisma | Execução de 02/12/2026 com 3.309 cartas: ROI médio de 66% nas 20 melhores oportunidades, já descontando taxas, frete e câmbio | [pokemon-tcg-price-analyzer](https://github.com/arefosco/pokemon-tcg-price-analyzer) |
| **NF Analytics** | Empresa sem visão consolidada de faturamento e clientes | Python, ETL, JSON, HTML/JS, Vercel | Pipeline de notas fiscais (XML/PDF) até o painel de faturamento, concentração de receita e clientes a reativar. O case público usa dados fictícios; o projeto real é privado | [Case (dados fictícios)](cases/nf-analytics/README.md) |
| **Airbnb Milão** | O que faz o preço da diária variar | Python, pandas | 15.524 anúncios após limpeza; diária média de € 176,44; 91,7% são imóveis inteiros; Duomo é o bairro mais caro (€ 249,50) | [airbnb_data_analysis_milan](https://github.com/arefosco/airbnb_data_analysis_milan) |
| **Panorama COVID-19 no Brasil** | Leitura de dados públicos da pandemia | Python, pandas | Até 30/11/2022, o Brasil era o 2º país em mortes (689.665) e tinha a menor razão casos/morte (51,08) entre os 5 países com mais casos | [panorama-covid-19-brasil](https://github.com/arefosco/panorama-covid-19-brasil) |

## Stack

- **Dados:** SQL (SQLite, DuckDB, PostgreSQL), Python (pandas, scikit-learn, imbalanced-learn, XGBoost, Optuna)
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
