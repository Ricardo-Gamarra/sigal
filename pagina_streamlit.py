import streamlit as st
from automacao_caixa import executar_automacao

st.set_page_config(page_title="Automação CAIXA", layout="centered")

st.title("Automação CAIXA – Processos")

st.info("Clique no botão para executar a automação no Edge (sessão já autenticada).")

if st.button("Executar Automação"):
    with st.spinner("Executando automação..."):
        try:
            resultado = executar_automacao()
            st.success(resultado)

            st.image("tabela1_completa.png", caption="Tabela 1")
            st.image("tabela2_completa.png", caption="Tabela 2")

        except Exception as e:
            st.error(f"Erro ao executar a automação: {e}")
