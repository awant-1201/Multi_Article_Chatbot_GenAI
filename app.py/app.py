# app.py

import streamlit as st
import pickle
from langchain.chains import RetrievalQAWithSourcesChain
from langchain.vectorstores import FAISS
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.prompts import PromptTemplate

# -------------------------
# Load FAISS Vector Store
# -------------------------
@st.cache_resource
def load_vectorstore():
    with open("faiss_store_open.pkl", "rb") as f:
        vectorstore = pickle.load(f)
    return vectorstore

vectorstore = load_vectorstore()

# -------------------------
# Initialize the Retrieval QA Chain
# -------------------------
@st.cache_resource
def load_qa_chain():
    # You can define a custom prompt if needed
    template = """
    You are a helpful assistant. Use the following context to answer the question.
    
    Context: {context}
    
    Question: {question}
    """
    PROMPT = PromptTemplate(template=template, input_variables=["context", "question"])
    
    qa_chain = RetrievalQAWithSourcesChain.from_chain_type(
        llm=None,  # Replace with your LLM if needed
        retriever=vectorstore.as_retriever(),
        chain_type_kwargs={"prompt": PROMPT}
    )
    return qa_chain

qa_chain = load_qa_chain()

# -------------------------
# Streamlit App
# -------------------------
st.set_page_config(page_title="Multi-Article Chatbot", page_icon="🤖")
st.title("🤖 Multi-Article Chatbot")

user_question = st.text_input("Ask a question about your articles:")

if st.button("Get Answer"):
    if user_question:
        with st.spinner("Fetching answer..."):
            result = qa_chain.run(user_question)
        st.markdown("**Answer:**")
        st.write(result)
    else:
        st.warning("Please enter a question.")


