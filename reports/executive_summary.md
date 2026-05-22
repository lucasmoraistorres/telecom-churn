# Executive Summary - Telco Customer Churn

## Contexto executivo

Este projeto analisa o churn de clientes de uma empresa de telecomunicacoes usando o dataset publico **Telco Customer Churn**, do Kaggle. A pergunta central de negocio e direta: **quais clientes tem maior probabilidade de cancelar e quais alavancas podem reduzir esse risco?**

O projeto foi estruturado como um case corporativo, com pipeline reprodutivel, limpeza de dados, engenharia de atributos, analise exploratoria, modelagem preditiva e recomendacoes para decisao executiva.

## Principais conclusoes de negocio

1. **Contrato mensal e o maior sinal estrutural de risco.** Clientes em contratos month-to-month tendem a cancelar muito mais do que clientes em contratos anuais ou bienais.
2. **Clientes novos concentram churn.** A primeira fase do relacionamento e critica: baixa tenure indica menor habito de uso, menor custo de troca e maior sensibilidade a friccoes iniciais.
3. **Ausencia de suporte e seguranca aumenta vulnerabilidade.** Clientes sem TechSupport, OnlineSecurity ou servicos correlatos tendem a perceber menos valor agregado.
4. **Cobrança mensal elevada pode intensificar pressao de preço.** Clientes com alto MonthlyCharges e baixo nivel de servicos adicionais merecem monitoramento especial.
5. **Metodo de pagamento sinaliza comportamento de risco.** Segmentos associados a menor comprometimento recorrente costumam apresentar maior churn.
6. **Profundidade do relacionamento protege a base.** Maior quantidade de servicos contratados tende a criar conveniencia, valor percebido e maior resistencia ao cancelamento.

## Segmentos prioritarios para acao

Prioridade alta:

- Clientes com contrato mensal, tenure ate 12 meses e cobranca mensal alta.
- Clientes de internet fibra sem suporte tecnico ou seguranca online.
- Clientes com poucos servicos adicionais e metodo de pagamento associado a maior churn.

Prioridade media:

- Clientes entre 13 e 24 meses com aumento de cobranca ou baixa profundidade de relacionamento.
- Clientes com streaming contratado, mas sem protecao, backup ou suporte.

Prioridade defensiva:

- Clientes long-term com alto valor mensal. O churn pode ser menor, mas o impacto financeiro por cliente e maior.

## Recomendacoes executivas

- Criar uma **jornada de onboarding de 90 dias** para clientes novos, com acompanhamento proativo e comunicacao de valor.
- Incentivar migracao de clientes month-to-month para contratos anuais com beneficios tangiveis, sem depender apenas de desconto.
- Oferecer bundles de **TechSupport + OnlineSecurity** para segmentos de maior risco.
- Monitorar clientes com alto MonthlyCharges e baixo services_count para campanhas de reprecificacao, bundle ou upgrade orientado a valor.
- Usar o modelo preditivo para gerar listas semanais de clientes propensos ao churn e priorizar contato por valor esperado.

## Como usar os resultados

Os notebooks contam a historia analitica completa. Para gerar os artefatos automaticamente, execute:

```bash
python scripts/run_pipeline.py
```

O pipeline gera:

- bases processadas em `data/processed/`
- metricas dos modelos em `reports/model_metrics.csv`
- segmentos de risco em `reports/high_risk_segments.csv`
- graficos executivos em `reports/figures/`
- importancia de variaveis em `reports/feature_importance.csv`

