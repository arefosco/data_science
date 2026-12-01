# NF Analytics: painel de faturamento a partir de notas fiscais

🇧🇷 Português · [🇺🇸 English](README.en.md)

![Painel com dados fictícios](nf-analytics-demo.png)

> **Todos os números e nomes desta página são fictícios.** O projeto real roda com notas fiscais de uma empresa e fica em repositório privado. O print acima foi gerado com o mesmo painel, alimentado por um `data.json` sintético com o mesmo formato do real.

## Problema de negócio

Uma empresa de uniformes não tinha uma visão consolidada de **quanto faturou, com quem e quais clientes deixaram de comprar**. A informação existia apenas espalhada em centenas de notas fiscais (XML e PDF).

## Abordagem

1. **Extração** (`extract.py`): lê o XML da NF-e ou o texto do DANFE em PDF e extrai destinatário, documento, valor e data de emissão.
2. **Agregação** (`build.py`): agrupa por cliente, mês e ano, remove notas duplicadas, registra a qualidade dos dados (arquivos ilegíveis, notas sem valor ou sem data) e gera um único `data.json` **sem CNPJ, endereço ou valor por nota**.
3. **Painel** (HTML + JS estático): indicadores, faturamento mensal e anual, top 12 clientes, concentração de receita nos 10 maiores, alertas de qualidade dos dados e lista de **oportunidades**: clientes que compraram em 2024 ou 2025 e ainda não em 2026.
4. **Atualização automática:** uma rotina mensal reprocessa as notas e só publica se os dados mudarem. O deploy é feito na Vercel.

## O que o painel responde

- Quanto faturamos por mês e por ano, e qual o ticket médio?
- Quão dependentes somos dos 10 maiores clientes?
- Quais clientes pararam de comprar e quanto faturamento isso representa? Essa lista vira a pauta comercial de reativação.

## Stack

Python (stdlib e leitura de PDF), JSON, HTML/JS, Vercel, agendamento via launchd.
