import os
from pathlib import Path

import streamlit as st
from groq import Groq

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Locate the knowledge base folder
BASE_DIR = Path(__file__).resolve().parent.parent.parent
KNOWLEDGE_DIR = BASE_DIR / "knowledge_base"


def load_documents():

    documents = []

    if not KNOWLEDGE_DIR.exists():
        return documents

    for file in KNOWLEDGE_DIR.glob("*.txt"):

        content = file.read_text(encoding="utf-8")

        documents.append({
            "name": file.name,
            "content": content
        })

    return documents


def retrieve_documents(question, documents):

    if not documents:
        return []

    texts = [doc["content"] for doc in documents]

    vectorizer = TfidfVectorizer(stop_words="english")

    matrix = vectorizer.fit_transform(texts + [question])

    similarities = cosine_similarity(
        matrix[-1],
        matrix[:-1]
    )[0]

    best_index = similarities.argmax()

    if similarities[best_index] <= 0:
        return []

    return [documents[best_index]]


def generate_answer(question):

    documents = load_documents()

    relevant_docs = retrieve_documents(
        question,
        documents
    )

    if not relevant_docs:

        return (
            "I could not find relevant information "
            "in the IT knowledge base."
        ), []

    context = "\n\n".join(
        doc["content"] for doc in relevant_docs
    )

    api_key = st.secrets.get(
        "GROQ_API_KEY",
        os.getenv("GROQ_API_KEY")
    )

    if not api_key:

        return (
            "Knowledge base search worked, but the LLM "
            "is not configured. Please add GROQ_API_KEY "
            "to Streamlit Secrets."
        ), [doc["name"] for doc in relevant_docs]

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an enterprise IT support assistant. "
                    "Answer using only the provided knowledge base. "
                    "If information is insufficient, say so. "
                    "Never invent company policies or claim to have "
                    "performed system changes."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Knowledge Base:\n{context}\n\n"
                    f"Employee Question:\n{question}"
                )
            }
        ],
        temperature=0.2,
        max_completion_tokens=800
    )

    answer = response.choices[0].message.content

    sources = [
        doc["name"] for doc in relevant_docs
    ]

    return answer, sources
