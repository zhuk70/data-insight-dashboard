# 📊 Data Insight Dashboard API

Backend desenvolvido em Python para análise de arquivos CSV, armazenamento em banco de dados e geração de insights.

## 🚀 Tecnologias Utilizadas

- Python
- FastAPI
- SQL
- Pandas
- SQLite / PostgreSQL
- Git & GitHub

## 📌 Funcionalidades

- Upload de arquivos CSV
- Processamento e análise de dados
- Armazenamento estruturado em banco
- API REST para consulta de informações
- Organização modular (backend estruturado)

## 🧠 Objetivo do Projeto

Este projeto foi desenvolvido com foco em:

- Praticar construção de APIs REST
- Integração com banco de dados
- Manipulação e análise de dados com Python
- Estruturação de projeto backend profissional

## 🛠 Como Rodar o Projeto

```bash
git clone https://github.com/Zhuk70/data-insight-dashboard.git
cd data-insight-dashboard
python -m venv venv
venv\Scripts\activate
pip install -r backend/requirements.txt
uvicorn app.main:app --reload
