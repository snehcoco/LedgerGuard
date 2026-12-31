"""Streamlit interface for the RAG knowledge assistant."""


def render_knowledge_assistant() -> None:
    import streamlit as st

    uploaded = st.file_uploader("Upload fraud policy document", type=["pdf", "txt"])
    question = st.text_input("Ask a fraud prevention question")
    if uploaded and question:
        st.info("Index the uploaded document through the knowledge-base API, then ask your question.")
