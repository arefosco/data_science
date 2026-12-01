# NF Analytics: revenue dashboard built from invoices

[🇧🇷 Português](README.md) · 🇺🇸 English

![Dashboard with fictitious data](nf-analytics-demo.png)

> **All numbers and names on this page are fictitious.** The real project runs on a company's invoices and lives in a private repository. The screenshot above uses the same dashboard, fed by a synthetic `data.json` with the same schema as the real one.

## Business problem

A uniform manufacturer had no consolidated view of **how much it billed, to whom, and which customers stopped buying**. The information was spread across hundreds of Brazilian invoices (NF-e XML and PDF).

## Approach

1. **Extraction** (`extract.py`): parses the NF-e XML or the DANFE PDF text and extracts recipient, tax ID, amount and issue date.
2. **Aggregation** (`build.py`): groups by customer, month and year, drops duplicate invoices, tracks data quality (unreadable files, invoices missing amount or date) and produces a single `data.json` **without tax IDs, addresses or per-invoice amounts**.
3. **Dashboard** (static HTML + JS): KPIs, monthly and yearly revenue, top 12 customers, top-10 revenue concentration, data-quality warnings and a list of **win-back opportunities**: customers who bought in 2024 or 2025 but not yet in 2026.
4. **Automatic refresh:** a monthly job reprocesses the invoices and publishes only when the data changes. Deployed on Vercel.

## Questions the dashboard answers

- How much do we bill per month and per year, and what is the average ticket?
- How dependent are we on the top 10 customers?
- Which customers stopped buying, and how much revenue is at stake? That list becomes the sales team's win-back agenda.

## Stack

Python (stdlib and PDF parsing), JSON, HTML/JS, Vercel, launchd scheduling.
