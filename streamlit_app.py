"""Streamlit app for the Telecom Customer Churn project."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st


BASE_DIR = Path(__file__).resolve().parent

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from src.interfaces import *  # noqa: E402


st.set_page_config(
    page_title="Telecom Churn Analytics",
    layout="wide",
)

componentes()

st.markdown(
    """
    <div class="section-header">Telecom Churn Analytics</div>
    """, unsafe_allow_html=True)


# =========================================================
# ABAS E TITULO
# =========================================================


tab1, tab2, tab3 = st.tabs(["Problema de négocio", "Análise de Hipóteses", "Apresentação em vídeo"])

with tab1:

    slide_contexto()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    slide_hipoteses()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)


    
with tab2:

    # =========================================================
    # REVIEWS E ATRASO
    # =========================================================
    slide_panorama_geral()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    # =========================================================
    # H1
    # =========================================================
    slide_h1()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    # =========================================================
    # FRETE
    # =========================================================
    slide_h2()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    # =========================================================
    # CATEGORIAS
    # =========================================================
    slide_h3()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    # =========================================================
    # COMPLEXIDADE
    # =========================================================
    slide_h4()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    # =========================================================
    # MODELO
    # =========================================================
    slide_h5()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    slide_h6()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    slide_modelo()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)



    # =========================================================
    # RECOMENDAÇÕES
    # =========================================================
    slide_recomendacoes()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

    slide_conclusão()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)
    # =========================================================
    # FOOTER
    # =========================================================
    slide_sobre_projeto()
    st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)

with tab3:
    VIDEO_URL = "https://youtu.be/Vq1SRbGYzQM"
    st.video(VIDEO_URL)