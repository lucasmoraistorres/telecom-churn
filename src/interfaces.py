import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
FIGURES_DIR = BASE_DIR / "reports" / "figures"

def componentes():
    st.markdown("""
    <style>

    .section-title { 
        font-size: 2.2rem;
        font-weight: 600;
        margin-bottom: 0.3rem;
    }
                
    .section-header {
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 0.3rem;
    }
                
    .orange-line {
        width: 80px;
        height: 4px;
        background-color: #F58518;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
                
    .blue-line {
        width: 80px;
        height: 4px;
        background-color: #3B82F6;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
                
    .highlight-box {
        background-color: #EAF4FF;
        border-left: 6px solid #3B82F6;
        padding: 1.5rem;
        border-radius: 10px;
        font-size: 1.1rem;
        line-height: 1.7;
        margin-bottom: 1.5rem;
    }

    .hypothesis-card {
        padding: 1rem 0.5rem;
        margin-bottom: 1rem;
    }

    .h-code {
        color: #F97316;
        font-size: 1.7rem;
        font-weight: 800;
        margin-bottom: 0.6rem;
    }

    .h-text {
        font-size: 1rem;
        line-height: 1.2;
    }


    .section-text {
        font-size: 1.1rem;
        line-height: 1.8;
        margin-bottom: 3rem;
    }


    .card-title {
        text-align: center;
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 0.8rem;
    }

    .card-text {
        text-align: center;
        font-size: 1rem;
        line-height: 1.6;
        color: #333;
    }

    .footer-box {
        margin-top: 3rem;
        background: linear-gradient(90deg, #1f77b4, #4C78A8);
        color: white;
        padding: 1rem;
        border-radius: 12px;
        text-align: center;
        font-size: 1.1rem;
        font-weight: 600;
    }

    .insight-box-blue {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 14px;
        border-left: 6px solid #1f77b4;
    }
                
    .insight-box-orange {
    background-color: #f8f9fa;
    padding: 1.5rem;
    border-radius: 14px;
    border-right: 6px solid #F58518;
    } 
                
    .insight-box-recomendacoes {
    background-color: #f8f9fa;
    padding: 1.5rem;
    border-radius: 14px;
    border-left: 6px solid #F58518;
    border-right: 6px solid #1f77b4;
    }

    .insight-box-conclusão {
    background-color: #eaf4ff;
    padding: 1.5rem;
    border-radius: 14px;
    }   
                   
    .footer {
        text-align: center;
        color: #666;
        padding-top: 3rem;
        padding-bottom: 2rem;
        line-height: 1.8;
    } 
                
    .conclusion-header {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1.5rem;
    }

    .icon-box {
        width: 90px;
        height: 90px;
        border-radius: 50%;
        border: 4px solid #F97316;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        flex-shrink: 0;
    }

    .conclusion-title {
        font-size: 2rem;
        font-weight: 700;
        color: #0F172A;
    }
    </style>
    """, unsafe_allow_html=True)

def slide_contexto():
    st.markdown("""
    <div class="highlight-box">
    <div class="section-title">Contexto do Negócio</div>

    Em empresas de telecomunicações, conquistar um novo cliente costuma ser significativamente mais caro do que manter um cliente já existente.</br>
    Por isso, entender os motivos que levam ao cancelamento é uma das prioridades para áreas de retenção e relacionamento.
                
    Este projeto investigou quais fatores possuem maior associação com cancelamento de contrato
    e se seria possível antecipar clientes com maior risco de churn.
    </div>

    """, unsafe_allow_html=True)

def slide_hipoteses():

    # =====================================================
    # TÍTULO
    # =====================================================
    st.markdown("""
    <div class="section-title">
    Seis Perguntas Guiaram a Investigação
    </div>

    <div class="orange-line"></div>
    """, unsafe_allow_html=True)



    # =====================================================
    # GRID DAS HIPÓTESES
    # =====================================================
    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="hypothesis-card">
            <div class="h-code">H1</div>
            <div class="h-text">
            Clientes com contratos mensais cancelam mais
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="hypothesis-card">
            <div class="h-code">H2</div>
            <div class="h-text">
            Clientes novos possuem maior risco de churn
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="hypothesis-card">
            <div class="h-code">H3</div>
            <div class="h-text">
            Clientes sem suporte técnico cancelam mais
            </div>
        </div>
        """, unsafe_allow_html=True)


    with col2:

        st.markdown("""
        <div class="hypothesis-card">
            <div class="h-code">H4</div>
            <div class="h-text">
            Altos valores mensais aumentam churn
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="hypothesis-card">
            <div class="h-code">H5</div>
            <div class="h-text">
            Certos métodos de pagamento possuem maior churn
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="hypothesis-card">
            <div class="h-code">H6</div>
            <div class="h-text">
            Serviços adicionais reduzem cancelamento
            </div>
        </div>
        """, unsafe_allow_html=True)

def slide_panorama_geral():

    # =========================================================
    # TÍTULO
    # =========================================================
    st.header('Panorama Geral do Churn')

    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("""
        <div class='insight-box-blue'>
                    
        ##### Conclusão

        A análise mostrou que aproximadamente 26% dos clientes cancelaram seus serviços, indicando que o churn representa uma perda relevante dentro da base analisada.

        ##### Implicação Operacional

        O volume de cancelamentos justifica iniciativas específicas de retenção, já que pequenas reduções nessa taxa podem gerar impacto significativo na receita recorrente.

        ##### Observação

        Embora a maior parte dos clientes permaneça ativa, o percentual de churn é suficientemente elevado para indicar oportunidades claras de melhoria na experiência e fidelização.

        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.image(
            str(FIGURES_DIR / "01_churn_distribution.png"),
            width=600,

        )


def slide_h1():
        
    # =========================================================
    # TÍTULO
    # =========================================================
    st.header("H1- Contratos Mensais Concentram o Maior Risco")


    col1, col2 = st.columns([1, 1])


    with col1:
        st.image(
            str(FIGURES_DIR / "02_churn_by_contract.png"),
            use_container_width=True
        )

    with col2:

        st.markdown("""
        <div class='insight-box-orange'>
                    
        ##### Conclusão

        Clientes com contratos mensais apresentaram taxas de churn significativamente superiores às observadas em contratos anuais e bienais.

        ##### Implicação Operacional

        Estratégias que aumentem o comprometimento contratual podem contribuir para reduzir o risco de cancelamento e aumentar o tempo de permanência dos clientes.

        ##### Observação

        O efeito observado foi um dos mais fortes de toda a análise, indicando que o modelo contratual está fortemente associado ao comportamento de retenção.
                    
        </div>

        """, unsafe_allow_html=True)


def slide_h2():
    st.header("H2 - Clientes Recentes São Mais Vulneráveis")

    col1, col2 = st.columns([1, 1])   

    with col2:
        st.image(
            str(FIGURES_DIR / "03_churn_by_tenure_group.png"),
            use_container_width=True
        )

    with col1:
        st.markdown("""
    <div class='insight-box-blue'>
                    
    ##### Conclusão

    Os maiores índices de churn foram observados entre clientes com menor tempo de relacionamento, especialmente nos primeiros seis meses.

    ##### Implicação Operacional

    Os primeiros meses representam um período crítico da jornada do cliente e devem receber atenção especial por meio de estratégias de onboarding e acompanhamento.

    ##### Observação

    A taxa de churn diminui progressivamente conforme aumenta o tempo de permanência, sugerindo que clientes mais antigos tendem a desenvolver maior vínculo com a empresa.

    </div>
    """, unsafe_allow_html=True)

def slide_h3():

    st.header("H3 - Suporte Técnico Está Associado à Retenção")

    col1, col2 =     st.columns([1, 0.8])

    with col1:
        st.image(
            str(FIGURES_DIR / "04_churn_by_tech_support.png"),
            use_container_width=True
        )

    with col2:
        st.markdown("""
    <div class='insight-box-orange'>

    ##### Conclusão

    Clientes sem suporte técnico apresentaram taxas de churn substancialmente superiores às observadas entre aqueles que utilizam esse serviço.

    ##### Implicação Operacional

    Investimentos em suporte técnico podem contribuir não apenas para resolução de problemas, mas também para fortalecimento da retenção e redução de cancelamentos.

    ##### Observação

    A diferença observada sugere uma forte associação entre suporte e retenção, embora não seja possível afirmar causalidade apenas com essa análise.
    </div>
    """, unsafe_allow_html=True)

def slide_h4():
    st.header("H4 — Pressão de Preço e Cancelamento")

    col1, col2 = st.columns([1.3, 1])


    with col1:
        st.markdown("""
    <div class='insight-box-blue'>

    ##### Conclusão

    Clientes submetidos a maiores valores de cobrança apresentaram taxas de churn superiores às observadas nas faixas de menor gasto.

    ##### Implicação Operacional

    Os resultados sugerem que a percepção de custo-benefício pode influenciar a decisão de cancelamento, especialmente entre clientes de maior ticket.

    ##### Observação

    O efeito foi relevante, mas inferior ao observado em fatores como tempo de relacionamento e tipo de contrato.

    </div>
    """, unsafe_allow_html=True)

    with col2:
        st.image(
            str(FIGURES_DIR / "05_churn_by_monthly_charge_level.png"),
            use_container_width=True
        )

def slide_h5():
    
    st.header("H5 - Método de Pagamento Como Indicador de Risco")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            str(FIGURES_DIR / "06_churn_by_payment_method.png"),
            use_container_width=True
        )

    with col2:
        st.markdown("""
    <div class='insight-box-orange'>

    ##### Conclusão

    Clientes que utilizam Electronic Check apresentaram taxas de churn significativamente superiores às observadas nos demais métodos de pagamento.

    ##### Implicação Operacional

    O método de pagamento pode ser utilizado como variável de segmentação para identificar grupos com maior propensão ao cancelamento.

    ##### Observação

    O método de pagamento provavelmente não representa a causa direta do churn, mas sim um indicador comportamental associado a perfis específicos de clientes.

    </div>
    """, unsafe_allow_html=True)

def slide_h6():
    
    st.header("H6 - Engajamento com Serviços Reduz o Churn")

    col1, col2 = st.columns(2)



    with col1:
        st.markdown("""
    <div class='insight-box-blue'>

    ##### Conclusão

    A taxa de churn apresentou tendência de queda à medida que aumentava a quantidade de serviços contratados pelo cliente.

    ##### Implicação Operacional

    Estratégias de cross-sell e ampliação do portfólio contratado podem fortalecer o relacionamento e reduzir a probabilidade de cancelamento.

    ##### Observação

    O comportamento observado sugere que clientes mais integrados ao ecossistema da empresa desenvolvem maior resistência à troca de fornecedor.

    </div>
    """, unsafe_allow_html=True)
        
    with col2:
        st.image(
            str(FIGURES_DIR / "07_churn_by_services_count.png"),
            use_container_width=True
        )

def slide_modelo():
    
    st.header("Modelo Preditivo - Random Forest")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            str(FIGURES_DIR / "14_feature_importance.png"),
            use_container_width=True
        )

    with col2:

        st.markdown("""
    <div class='insight-box-orange'>

    ##### Conclusão

    Tempo de relacionamento, tipo de contrato e indicadores relacionados ao valor pago apareceram entre os fatores mais relevantes para as previsões do modelo.

    ##### Implicação Operacional

    Os resultados reforçam que retenção está fortemente associada à maturidade do relacionamento e ao nível de comprometimento do cliente com a empresa.

    ##### Observação

    As variáveis mais importantes do modelo são consistentes com os principais achados da análise exploratória, aumentando a confiança nos insights obtidos.
    </div>
    """, unsafe_allow_html=True)


def slide_recomendacoes():

    st.header("Recomendações estratégicas")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
    <div class='insight-box-recomendacoes'>

    ##### Onboarding e Retenção Inicial

    - Intensificar acompanhamento dos clientes nos primeiros 6 meses de relacionamento;
    - Implementar jornadas de onboarding mais estruturadas e proativas;
    - Priorizar ações preventivas para reduzir cancelamentos precoces.

    </div>
    """, unsafe_allow_html=True)


    with col2:
        st.markdown("""
    <div class='insight-box-recomendacoes'>

    ##### Estratégias para Clientes de Maior Risco

    - Desenvolver campanhas específicas para clientes em contratos mensais;
    - Criar incentivos para migração contratual;
    - Direcionar esforços de retenção para segmentos com maior probabilidade de churn.

    </div>
    """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
    <div class='insight-box-recomendacoes'>

    ##### Fortalecimento do Relacionamento

    - Incentivar a adoção de serviços complementares por meio de estratégias de cross-sell;
    - Ampliar a utilização de suporte técnico como ferramenta de fidelização;
    - Aumentar a profundidade do relacionamento para reduzir vulnerabilidade à concorrência.

    </div>
    """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
    <div class='insight-box-recomendacoes'>

    ##### Utilização de Modelos Preditivos

    - Implementar sistemas de identificação antecipada de clientes em risco;
    - Priorizar ações de retenção com base em scores preditivos;
    - Direcionar recursos para os clientes com maior probabilidade de cancelamento.

    </div>
    """, unsafe_allow_html=True)

def slide_conclusão():

    st.markdown("""

        
    <div class='insight-box-conclusão'>
        <div class="conclusion-header">
            <div class="icon-box">
                🎯
            </div>
            <div class="conclusion-title">
                Conclusão
            </div>
        </div>
    
    ###### O principal achado deste projeto é que o churn não ocorre de forma aleatória, mas segue padrões claros de comportamento.

    ###### Clientes nos primeiros meses de relacionamento, com contratos mensais e baixo nível de engajamento concentram o maior risco de cancelamento.

    ###### Ao mesmo tempo, fatores como suporte técnico, permanência na base e adoção de serviços adicionais estão associados a maiores níveis de retenção.

    ###### Isso demonstra que iniciativas focadas em relacionamento, engajamento e identificação antecipada de risco possuem potencial para reduzir perdas e aumentar o valor da base de clientes.

    </div>
    """, unsafe_allow_html=True)


def slide_sobre_projeto():
    st.markdown("""
    <div class='footer'>

    <hr>

    <b>Lucas Morais Torres</b><br>

    Data Science Portfolio Project

    <br><br>

    GitHub:<br>
    https://github.com/lucasmoraistorres/telecom-churn

    </div>
    """, unsafe_allow_html=True)
