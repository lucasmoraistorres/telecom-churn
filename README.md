# Telecom Customer Churn Analytics

Projeto completo de ciencia de dados para diagnosticar, explicar e prever churn em uma empresa de telecomunicacoes usando o dataset **Telco Customer Churn** do Kaggle.

O objetivo e tratar o problema como um case real de negocio: entender fatores de cancelamento, identificar segmentos de risco, construir features com racional comercial, treinar modelos preditivos e transformar os achados em recomendacoes executivas.

## Problema de negocio

Churn reduz receita recorrente, aumenta custo de aquisicao e enfraquece previsibilidade financeira. Para uma telecom, pequenas reducoes na taxa de cancelamento podem gerar impacto relevante em LTV, margem e crescimento liquido.

Este projeto responde a quatro perguntas:

- Quais fatores mais influenciam o churn?
- Quais perfis possuem maior risco de cancelamento?
- Quais acoes podem reduzir churn?
- Como prever clientes propensos a cancelar?

## Stack

- Python
- pandas e numpy
- scikit-learn
- matplotlib e seaborn
- plotly para analises interativas quando fizer sentido
- XGBoost como modelo opcional
- Jupyter notebooks

## Estrutura

```text
telecom-churn-project/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_modeling.ipynb
│   └── 05_business_insights.ipynb
├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── modeling.py
│   ├── plots.py
│   └── utils.py
├── scripts/
│   ├── download_data.py
│   └── run_pipeline.py
├── reports/
│   ├── figures/
│   └── executive_summary.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Hipoteses analisadas

1. Clientes com contratos mensais cancelam mais.
2. Clientes novos possuem maior risco de churn.
3. Clientes sem suporte tecnico cancelam mais.
4. Altos valores mensais aumentam churn.
5. Certos metodos de pagamento possuem maior churn.
6. Servicos adicionais reduzem cancelamento.

## Features de negocio

O projeto cria variaveis desenhadas para leitura executiva e uso em modelagem:

- `tenure_group`: estagio do ciclo de vida do cliente.
- `services_count`: profundidade do relacionamento com a empresa.
- `monthly_charge_level`: faixa comercial de cobranca mensal.
- `is_long_term_customer`: indicador de maturidade do relacionamento.
- `has_security_services`: presenca de servicos de seguranca, backup ou suporte.
- `has_streaming_services`: consumo de servicos de entretenimento.
- `charge_to_tenure_ratio`: pressao de preco ajustada pelo tempo de relacionamento.

## Modelagem

Modelos comparados:

- Baseline por classe majoritaria
- Logistic Regression
- Random Forest
- XGBoost, quando instalado

Metricas:

- accuracy
- precision
- recall
- f1-score
- ROC AUC

Para churn, **recall** e especialmente importante porque perder um cliente de alto risco pode custar mais do que abordar alguns clientes que nao cancelariam. Ainda assim, a decisao final deve equilibrar recall, precision e capacidade operacional da equipe de retencao.

## Principais insights esperados

Os notebooks e o pipeline calculam os numeros automaticamente. Em termos de negocio, o dataset normalmente mostra os seguintes padroes:

- contratos mensais concentram o maior risco estrutural;
- clientes de baixa tenure sao mais vulneraveis;
- ausencia de suporte tecnico e seguranca online aumenta churn;
- monthly charges altos podem indicar pressao de preco;
- metodo de pagamento ajuda a separar perfis comportamentais;
- maior quantidade de servicos tende a fortalecer retencao.

## Como executar

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Baixe ou valide o dataset:

```bash
python scripts/download_data.py
```

Execute o pipeline completo:

```bash
python scripts/run_pipeline.py
```

Ou abra os notebooks em ordem:

```bash
jupyter lab
```

## Dados

O dataset nao e versionado neste repositorio. Coloque o CSV em `data/raw/` ou use o script de download. O projeto procura automaticamente por nomes como:

- `WA_Fn-UseC_-Telco-Customer-Churn.csv`
- `Telco-Customer-Churn.csv`
- arquivos `.csv` contendo `telco` ou `churn` no nome

Fonte: [Kaggle - Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

## Exemplos visuais

Depois de executar `python scripts/run_pipeline.py`, o README passa a renderizar os principais gráficos executivos:

![Distribuicao de churn](reports/figures/01_churn_distribution.png)

![Churn por contrato](reports/figures/02_churn_by_contract.png)

![Comparacao de modelos](reports/figures/05_model_comparison.png)

![Matriz de confusao](reports/figures/07_confusion_matrix_best_model.png)

## Artefatos gerados

Depois de executar o pipeline:

- `data/processed/01_clean_telco.csv`
- `data/processed/02_feature_engineered_telco.csv`
- `reports/model_metrics.csv`
- `reports/high_risk_segments.csv`
- `reports/feature_importance.csv`
- `reports/figures/*.png`

## Conclusao executiva

O churn de telecom nao deve ser tratado apenas como uma classificacao binaria. Ele combina ciclo de vida, tipo de contrato, percepcao de valor, suporte, composicao de servicos e pressao de preco. A recomendacao central e usar o modelo como mecanismo de priorizacao, mas transformar as acoes em jornadas comerciais especificas por segmento.

Este repositorio foi desenhado para demonstrar uma abordagem senior: clareza de negocio, arquitetura limpa, reproducibilidade, interpretabilidade e comunicacao executiva.
