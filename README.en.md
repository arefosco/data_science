<p align="center"><img src="banner.png" alt="Banner"></p>

# André Refosco — Data Science & Applied AI for Business | ML, LLMs & Dashboards

[🇧🇷 Português](README.md) · 🇺🇸 English

I turn operational data into decisions: I extract, organize and analyze business data with **SQL and Python**, deliver **BI** dashboards, and build **LLM** tools (search, agents and automations) that solve real business problems. My background in project management and agile (CSM®) helps me tie analysis to business outcomes.

---

## Featured cases

| Case | Business problem | Stack | Verified result | Link |
|---|---|---|---|---|
| **Olist Retail (SQL + Looker Studio)** | Where a marketplace loses revenue and satisfaction | PostgreSQL, Docker, SQL (CTEs, window functions, cohort), Looker Studio | Across 100k orders, a 4–7 day delay drops the average rating from 4.31 to 2.10; the worst 30% of sellers account for 53.9% of delays; only 3.04% of customers buy again | [varejo-sql-dashboard](https://github.com/arefosco/varejo-sql-dashboard) · [dashboard](https://datastudio.google.com/reporting/a7215b0d-a048-4788-b02a-f96e7cac442b) |
| **Normas RAG** | Engineers lose time looking up clauses across hundreds of technical-standard PDFs | Python, SQLite FTS5, PyMuPDF, OCRmyPDF, MCP, Docker, CI | Real collection of 263 PDFs (27,637 chunks) in a container; on 37 questions with a known answer, the right standard and clause are in the top 5 for 31 (84%), MRR@10 0.716 | [normas-rag](https://github.com/arefosco/normas-rag) |
| **AI agent team for BIM projects** | Coordinating engineering disciplines (architecture, structure, MEP, HVAC, fire safety) | LLMs, Claude Code, MCP, IFC | 9 agents with roles and P0–P6 gates; pilot case of a house in Toledo-PR from brief to schematic design (site coverage 44.4%, permeable area 47.3%) with an [interactive 3D model](https://arefosco.github.io/bim-ai-agents/) | [bim-ai-agents](https://github.com/arefosco/bim-ai-agents) |
| **Deforestation in an Indigenous Territory (computer vision)** | Monitor vegetation loss, a sign of illegal mining, with public data | Python, Earth Engine, GDAL, OpenCV | Igarapé Lage territory (RO), 2013–2023: dense vegetation −1.30 p.p. (≈ 1,400 ha) via NDVI + Otsu, validated against MapBiomas (forest −1.81 p.p.) | [Case](cases/desmatamento-terra-indigena/README.md) |
| **Uniform Insights** | A uniform manufacturer chose colors, fabrics and fits by gut feeling | Next.js, Prisma, PostgreSQL, AI agents, Scrum | Planned in 5 phases and 21 sprints; 18 sprints delivered (≈ 86%) and released on 2026-01-22, with cuts shown in the planned vs. delivered table | [uniform-trends-insights](https://github.com/arefosco/uniform-trends-insights) |
| **Pokémon TCG Price Analyzer** | Find card price arbitrage across the US, Europe and Brazil | TypeScript, Next.js, Prisma | Run of 2026-12-02 with 3,309 cards: 66% average ROI on the top 20 opportunities, net of fees, shipping and FX | [pokemon-tcg-price-analyzer](https://github.com/arefosco/pokemon-tcg-price-analyzer) |
| **NF Analytics** | A company had no consolidated view of revenue and customers | Python, ETL, JSON, HTML/JS, Vercel | Pipeline from invoices (XML/PDF) to a dashboard with revenue, concentration and customers to win back. The public case uses fictitious data; the real project is private | [Case (fictitious data)](cases/nf-analytics/README.md) |
| **Airbnb Milan** | What drives nightly prices | Python, pandas | 15,524 listings after cleaning; average nightly rate €176.44; 91.7% are entire homes; Duomo is the priciest area (€249.50) | [airbnb_data_analysis_milan](https://github.com/arefosco/airbnb_data_analysis_milan) |
| **COVID-19 in Brazil** | Reading public pandemic data | Python, pandas | As of 2022-11-30, Brazil ranked 2nd in deaths (689,665) and had the lowest cases-per-death ratio (51.08) among the 5 countries with the most cases | [panorama-covid-19-brasil](https://github.com/arefosco/panorama-covid-19-brasil) |

## Stack

- **Data:** SQL (SQLite, DuckDB, PostgreSQL), Python (pandas, scikit-learn, imbalanced-learn, XGBoost, Optuna)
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
