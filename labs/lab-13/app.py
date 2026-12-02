"""UPI Help Chat: a Streamlit chat app over the UPI FAQ pages, with feedback buttons and a KPI log."""
import os
import csv
import glob
import time
import uuid
import datetime

import pandas as pd
import streamlit as st
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

GEMINI_MODEL = "gemini-3.5-flash-lite"      # change here if Google renames the free-tier model
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LOG_FILE = "kpi_log.csv"
LOG_FIELDS = ["id", "time", "question", "answer_found", "latency_s", "input_tokens", "output_tokens", "feedback"]
PRICE_IN, PRICE_OUT = 0.10, 0.40       # example paid-tier US$ per million tokens; check the current price list
NOT_FOUND = "I could not find this in the UPI FAQs."

st.set_page_config(page_title="UPI Help Chat", page_icon="💬")


def get_api_key():
    """Read the Gemini key from Streamlit secrets or the environment, or ask for it in the sidebar."""
    try:
        if "GOOGLE_API_KEY" in st.secrets:
            return st.secrets["GOOGLE_API_KEY"]
    except Exception:                  # no secrets.toml file
        pass
    if os.environ.get("GOOGLE_API_KEY"):
        return os.environ["GOOGLE_API_KEY"]
    return st.sidebar.text_input("Gemini API key", type="password")


@st.cache_resource(show_spinner="Building the FAQ index...")
def load_store():
    """Split the FAQ pages into one chunk per question and index them in FAISS (runs once per session)."""
    splitter = MarkdownHeaderTextSplitter([("#", "page"), ("##", "section"), ("###", "question")], strip_headers=False)
    chunks = []
    for path in sorted(glob.glob("data/upi_faq/*.md")):
        text = open(path, encoding="utf-8").read()
        url = [line for line in text.splitlines() if line.startswith("Source:")][0].split()[1]
        for doc in splitter.split_text(text):
            if "question" in doc.metadata:
                doc.metadata["url"] = url
                chunks.append(doc)
    return FAISS.from_documents(chunks, HuggingFaceEmbeddings(model_name=EMBED_MODEL))


PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You are a helpful assistant for UPI users in India. Answer ONLY from the numbered FAQ extracts below and cite "
     f"them as [1], [2] and so on. If the extracts do not contain the answer, reply exactly: \"{NOT_FOUND}\" "
     "Keep answers short and in plain language.\n\nFAQ extracts:\n{context}"),
    ("human", "{question}"),
])


def answer(question, api_key):
    """Retrieve 4 FAQ chunks, ask Gemini, and return a dict with the answer, its sources,
    the latency in seconds and the input and output token counts."""
    # Your code here


def log_interaction(row):
    """Append one question (a dict with the LOG_FIELDS keys) to LOG_FILE, writing the header the first time."""
    # Your code here


def save_feedback(message_id):
    """Store the thumbs-up (1) or thumbs-down (0) the user gave to one answer in LOG_FILE."""
    # Your code here


def show_kpis():
    """Show the running KPIs from LOG_FILE in the sidebar."""
    # Your code here


st.title("💬 UPI Help Chat")
st.caption("Answers come only from NPCI's UPI and BHIM FAQ pages. Do not share your UPI PIN or OTP with anyone.")
api_key = get_api_key()
load_store()                           # build the index before the first question

# Your code here: keep the chat history in st.session_state, show it, read new questions with st.chat_input,
# answer them, log them, add feedback buttons, and show the KPIs
