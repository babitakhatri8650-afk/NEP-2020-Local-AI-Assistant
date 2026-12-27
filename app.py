
import streamlit as st

from src.rag import generate_answer


st.set_page_config(
    page_title="NEP 2020 AI Assistant",
    page_icon="📚",
    layout="centered"
)

st.title("📚 NEP 2020 AI Assistant")

st.write(
    "Ask questions about the National Education Policy 2020. "
    "This assistant uses a local AI model and document retrieval."
)

question = st.text_input(
    "Enter your question:"
)

if st.button("Get Answer"):

    if question.strip():

        with st.spinner("Searching the document and generating answer..."):

            try:
                answer = generate_answer(question)

                st.subheader("AI Answer")
                st.write(answer)

            except Exception as error:
                st.error(f"An error occurred: {error}")

    else:
        st.warning("Please enter a question.")

st.divider()

st.caption(
    "Powered by Ollama, Llama 3.2 (1B), "
    "FAISS and Sentence Transformers."
)
