<p align="center"><img src="banner.png" alt="Banner"></p>

# André Refosco — Data Science & Applied AI for Business | ML, LLMs & Dashboards

[🇧🇷 Português](README.md) · 🇺🇸 English

I turn operational data into decisions: I extract, organize and analyze business data with **SQL and Python**, deliver **BI** dashboards, and build **LLM** tools (search, agents and automations) that solve real business problems. My background in project management and agile (CSM®) helps me tie analysis to business outcomes.

---

## Featured cases

| Case | Business problem | Stack | Link |
|---|---|---|---|
| **Olist Retail (SQL + Looker Studio)** | Where a marketplace loses revenue and satisfaction: 100k orders in PostgreSQL (Docker), star schema, 10 analytical queries and a dashboard. A 4+ day delay drops the score from 4.3 to 2.1; 30% of sellers account for 54% of delays; 3% repeat rate. | PostgreSQL, Docker, SQL, Looker Studio | [varejo-sql-dashboard](https://github.com/arefosco/varejo-sql-dashboard) |
| **NF Analytics** | A company had no consolidated view of revenue and customers. The pipeline reads Brazilian invoices (NF-e XML/PDF), aggregates them by customer, month and year, and publishes a dashboard with revenue, revenue concentration and customers who stopped buying (win-back opportunities). | Python, ETL, JSON, HTML/JS, Vercel | [Case (fictitious data)](cases/nf-analytics/README.en.md) |
| **Normas RAG** | Engineers spent too long looking up clauses across hundreds of technical-standard PDFs. A clause-level search index (SQLite FTS5) exposed as an MCP server so AI agents can query and cite standards: 280 documents, ~32k indexed chunks, evaluated by top-5 hit rate. | Python, SQLite FTS5, PyMuPDF, MCP, LLMs | [normas-rag](https://github.com/arefosco/normas-rag) |
| **AI agent team for BIM projects** | Coordinating engineering disciplines (architecture, structure, MEP, HVAC, fire safety). A team of 9 LLM agents with defined roles (project manager, BIM manager, reviewer, etc.), approval gates and standards lookup through Normas RAG. | LLMs, agents, MCP | [bim-ai-agents](https://github.com/arefosco/bim-ai-agents) |
| **Uniform Insights** | A uniform manufacturer chose colors, fabrics and fits by gut feeling. A trend-intelligence app **planned in 5 phases and 21 sprints** (spec, backlog and plan published) and executed sprint by sprint with an AI agent, with a planned-vs-delivered breakdown. | Next.js, Prisma, PostgreSQL, AI agents, Scrum | [uniform-trends-insights](https://github.com/arefosco/uniform-trends-insights) |
| **Deforestation in an Indigenous Territory (computer vision)** | Monitor vegetation loss (a sign of illegal mining) using public data. Landsat 8 via Google Earth Engine, NDVI and Otsu segmentation (OpenCV) within the official FUNAI boundary, validated against MapBiomas: 1.3 to 1.8 p.p. of forest lost from 2013 to 2023 in the Igarapé Lage territory (Rondônia), accelerating in 2023 and concentrated on the edges. | Python, Earth Engine, GDAL, OpenCV | [Case](cases/desmatamento-terra-indigena/README.en.md) |
| **Pokémon TCG Price Analyzer** | Find arbitrage opportunities by comparing card prices across TCGplayer (US), Cardmarket (EU) and the Brazilian market. | TypeScript, Next.js, Prisma | [pokemon-tcg-price-analyzer](https://github.com/arefosco/pokemon-tcg-price-analyzer) |
| **Airbnb Milan** | Exploratory analysis of Airbnb listings in Milan to understand what drives nightly prices. | Python, pandas | [airbnb_data_analysis_milan](https://github.com/arefosco/airbnb_data_analysis_milan) |
| **COVID-19 in Brazil** | Analysis of public pandemic data in Brazil (cases, deaths and trends). | Python, pandas | [panorama-covid-19-brasil](https://github.com/arefosco/panorama-covid-19-brasil) |

## Stack

- **Data:** SQL (SQLite, DuckDB, PostgreSQL), Python (pandas, scikit-learn, PyCaret)
- **BI:** Looker Studio, Power BI, web dashboards
- **AI:** LLMs, RAG and text search, agents, MCP, computer vision (OpenCV)
- **Engineering:** FastAPI, Git, Docker

## Studies

Course and study notebooks from 2022–2023 live in [`estudos/`](estudos/) (in Portuguese). In December 2026 they went through a method review: two were fixed and re-run, one got a warning, and two were archived.

- [Telecom churn, **corrected version**](estudos/churn_v2_corrigido.ipynb): pipeline with undersampling inside cross-validation and Optuna on training data only. Test set: ROC AUC 0.852, recall 0.807. The [2022 original](<estudos/Projeto_Churn_Prediction_para_uma_empresa_de_Telecomunicações.ipynb>) leaked test data into tuning.
- [Breast cancer detection, **corrected version**](estudos/cancer_mama_v2_corrigido.ipynb): stratified cross-validation, focused on malignant recall. Test set: recall 0.925, ROC AUC 0.996. The [original](estudos/meu_projeto-machine-learning-detec-cancer-mama.ipynb) used the `id` column as a feature.
- [Titanic: survival classification](<estudos/meu_projeto-titanic/Meu_Projeto-titanic.ipynb>): learning exercise. Accuracy was measured on the training set (warning in the notebook).
- [Suicide rates in Brazil](<estudos/meu_projeto-setembro-amarelo.ipynb>)
- [Waffle charts in Python](<estudos/meu_projeto-grafico-waffle-em-python.ipynb>)
- [Airbnb Milan (original notebook)](<estudos/airbnb_data_analysis_milan.ipynb>)
- [Statistics, parts 1 and 2 (Alura)](estudos/Alura/)

Archived as incomplete or methodologically flawed: [`estudos/arquivo/`](estudos/arquivo/) (PyCaret classification and credit risk).

## Contact

- LinkedIn: [linkedin.com/in/andrerefosco](https://www.linkedin.com/in/andrerefosco/)
- GitHub: [github.com/arefosco](https://github.com/arefosco)
