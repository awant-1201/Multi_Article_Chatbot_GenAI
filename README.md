"""
# Multi-Article Chatbot 🤖

A Generative AI-powered chatbot that can answer questions from multiple articles or documents.
Built using LangChain, FAISS, and Streamlit.

## Features
- Ask questions about multiple articles and get contextual answers.
- Uses vector similarity search (FAISS) for retrieving relevant content.
- Easy-to-use web interface via Streamlit.
- Supports adding your own articles for retrieval.

## Folder Structure
multi-article-chatbot/
│
├── app.py                  # This file
├── faiss_store_open.pkl    # Pre-built FAISS vector store of your articles
├── requirements.txt        # Required Python packages
└── data/                   # Optional: Raw articles if you want to rebuild FAISS store

## Installation
1. Clone the repository
   ```bash
   git clone https://github.com/yourusername/multi-article-chatbot.git
   cd multi-article-chatbot
