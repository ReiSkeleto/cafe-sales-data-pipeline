# ☕ Análise de Vendas de Café — Pipeline em Python

Este projeto tem como objetivo demonstrar a construção de um **pipeline de tratamento e análise de dados** utilizando **Python e Pandas**, partindo de dados brutos até a geração de insights analíticos.

O foco do projeto não é apenas a análise final, mas **todo o processo de limpeza, validação, automação e organização do código**, simulando um cenário real de trabalho com dados inconsistentes.

---

## 🎯 Objetivo do Projeto

- Tratar uma base de dados de vendas com erros reais:
  - Valores nulos
  - Tipos incorretos
  - Textos em colunas numéricas
  - Valores negativos inválidos
- Automatizar o processo de limpeza
- Criar novas features para análise
- Gerar métricas que ajudem na tomada de decisão

---

## 🗂 Estrutura do Projeto

---

## ⚙️ Funcionamento do Pipeline

O pipeline foi construído de forma modular para facilitar manutenção, leitura e reaproveitamento.

### 🔹 1. Leitura dos dados
Arquivo: `io.py`

- Localiza arquivos `.csv`
- Garante que o arquivo exista antes de carregar
- Evita erros silenciosos de caminho

---

### 🔹 2. Limpeza de dados numéricos
Arquivo: `cleaning.py`

- Conversão segura para tipos numéricos
- Tratamento de textos em colunas numéricas (ex: `"two" → 2`)
- Substituição de valores inválidos por `NaN`

---

### 🔹 3. Recuperação de dados faltantes

Sempre que possível:
- Calcula `Total Spent` usando `Quantity × Price Per Unit`
- Recupera valores ausentes quando duas das três variáveis estão disponíveis
- Remove valores negativos inválidos

---

### 🔹 4. Tratamento de dados textuais

- Padronização de valores inválidos (`UNKNOWN`, `ERROR`)
- Conversão segura de datas com tratamento de erros

---

### 🔹 5. Validação de qualidade
Arquivo: `validation.py`

- Alertas para colunas com alta taxa de valores nulos
- Indicação de dados potencialmente não confiáveis
- Garantia de consistência antes da análise

---

### 🔹 6. Criação de Features
Arquivo: `features.py`

- Extração de mês e dia da semana
- Criação da métrica de ticket médio
- Preparação dos dados para análise exploratória

---

### 🔹 7. Execução do pipeline
Arquivo: `pipeline.py`

Centraliza todo o fluxo:
- Leitura
- Limpeza
- Validação
- Feature engineering

Retorna um DataFrame pronto para análise.

---

### 🔹 8. Execução final
Arquivo: `main.py`

- Executa o pipeline
- Cria diretórios automaticamente
- Salva os dados tratados em `data/processed/`

---

## 📊 Principais Insights Obtidos

- Café é o item com maior geração de ticket médio
- Determinadas lojas vendem menos, mas com maior valor médio por venda
- Existem períodos do mês e da semana com maior volume de vendas
- Alta presença de dados ausentes exige cautela na interpretação

---

## 🚀 Tecnologias Utilizadas

- Python
- Pandas
- NumPy
- Pathlib

---

## 📌 Observações Finais

Este projeto representa um **primeiro pipeline completo de dados**, focando em boas práticas, organização e clareza de código.

O objetivo principal foi consolidar fundamentos sólidos em:
- Manipulação de dados
- Automação
- Estruturação de projetos
- Pensamento analítico

---

## 📈 Próximos Passos

- Visualizações gráficas
- Análises mais profundas
- Novos datasets
- Storytelling com dados
