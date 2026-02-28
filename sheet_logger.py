import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from datetime import datetime

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

# ==================================================
# CONFIG
# ==================================================

SPREADSHEET_ID = "1c6L75aVAsZjHDfbx4fZQNN9ILwtz7PxHDJwnWuRfkS0"
MODEL_NAME = "google/flan-t5-small"  # < 1GB, CPU safe

# ==================================================
# GOOGLE SHEETS API (NO GSPREAD, NO DRIVE)
# ==================================================

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

creds = Credentials.from_service_account_file(
    "credentials.json",
    scopes=SCOPES
)

sheets_service = build("sheets", "v4", credentials=creds)

def log_to_sheet(user_msg, bot_msg, model_name):
    sheets_service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:D",
        valueInputOption="RAW",
        body={
            "values": [[
                datetime.now().isoformat(),
                user_msg,
                bot_msg,
                model_name
            ]]
        }
    ).execute()

# ==================================================
# LOAD LIGHTWEIGHT MODEL
# ==================================================

@st.cache_resource
def load_model():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
    return tokenizer, model

tokenizer, model = load_model()

def generate_response(text):
    inputs = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=150
        )
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

# ==================================================
# STREAMLIT UI
# ==================================================

st.set_page_config(page_title="Offline LLM Chatbot", layout="centered")

st.title("🤖 Offline LLM Chatbot")
st.caption("Open-source • <1GB model • CPU-only • Google Sheets logging")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = generate_response(user_input)
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})

    try:
        log_to_sheet(user_input, reply, "flan-t5-small")
    except Exception as e:
        st.warning(f"Sheet logging failed: {e}")
