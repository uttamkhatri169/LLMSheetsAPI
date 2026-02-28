# 🤖 Offline LLM Chatbot with Google Sheets Logging

A lightweight, **CPU-friendly** AI chatbot built with Streamlit and open-source Hugging Face models. Every conversation is automatically logged to a **Google Sheet** in real time — no GPU required, no expensive API calls.

---

## ✨ Features

| Feature | Details |
|---|---|
| 🧠 **Offline LLM** | Uses `google/flan-t5-small` — under 1 GB, runs entirely on CPU |
| 💬 **Chat Interface** | Clean, real-time chat UI powered by Streamlit |
| 📊 **Google Sheets Logging** | Every Q&A pair is automatically appended to a Google Sheet |
| 🔒 **Service Account Auth** | Secure, keyless authentication via a Google service account JSON |
| ⚡ **Cached Model Loading** | Model is loaded once and cached with `@st.cache_resource` |
| 🆓 **Fully Open-Source** | No paid APIs, no proprietary models |

---

## 🗂️ Project Structure

```
Pep 2/
├── app.py              # Main Streamlit app — UI + LLM inference + Sheets logging
├── llm.py              # Alternative LLM loader (TinyLlama-1.1B-Chat)
├── sheet_logger.py     # Standalone Google Sheets logging utility
├── credentials.json    # 🔑 Google service account key (DO NOT COMMIT)
├── requirements.txt    # Python dependencies
└── .gitignore          # Keeps secrets out of version control
```

### File Descriptions

- **`app.py`** — The heart of the application. Loads the `flan-t5-small` model, renders the Streamlit chat UI, generates responses, and logs every conversation turn to Google Sheets.
- **`llm.py`** — An alternative inference module using `TinyLlama/TinyLlama-1.1B-Chat-v1.0`. This is a decoder-only causal language model with a conversational prompt format and sampling-based generation.
- **`sheet_logger.py`** — A utility module that handles the Google Sheets API connection and the `log_to_sheet()` function. Imported by `app.py` to keep concerns separated.
- **`credentials.json`** — Your Google service account private key file. This is **never** committed to Git.

---

## 🛠️ Tech Stack

- **[Streamlit](https://streamlit.io/)** — Frontend chat UI framework
- **[Hugging Face Transformers](https://huggingface.co/docs/transformers)** — Model loading & text generation
- **[PyTorch](https://pytorch.org/)** — Tensor operations and inference backend
- **[Google Sheets API v4](https://developers.google.com/sheets/api)** — Conversation logging
- **[google-auth](https://google-auth.readthedocs.io/)** — Service account authentication
- **[google-api-python-client](https://github.com/googleapis/google-api-python-client)** — Google API client library

---

## ⚙️ Setup & Installation

### Prerequisites

- Python 3.9 or higher
- A Google Cloud project with the **Google Sheets API** enabled
- A **service account** with its JSON key downloaded as `credentials.json`

### 1. Clone the Repository

```bash
git clone https://github.com/TarunPh25/pep-2.git
cd pep-2
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate       # macOS / Linux
# venv\Scripts\activate        # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note:** The first run will also download the `flan-t5-small` model weights (~300 MB) from Hugging Face's model hub and cache them locally.

### 4. Configure Google Sheets Access

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a project (or select an existing one).
3. Enable the **Google Sheets API**.
4. Go to **IAM & Admin → Service Accounts**, create a service account, and download its JSON key.
5. Rename the downloaded key to `credentials.json` and place it in the project root.
6. Open your target Google Sheet and **share it** (Editor access) with the service account email (e.g., `your-sa@your-project.iam.gserviceaccount.com`).
7. Copy the **Spreadsheet ID** from the sheet URL:
   ```
   https://docs.google.com/spreadsheets/d/<SPREADSHEET_ID>/edit
   ```
8. Paste it into `app.py`:
   ```python
   SPREADSHEET_ID = "your-spreadsheet-id-here"
   ```

---

## 🚀 Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 📋 Google Sheets Log Format

Each conversation turn appends one row to `Sheet1` with the following columns:

| Column | Description |
|---|---|
| **A — Timestamp** | ISO 8601 datetime of the exchange |
| **B — User Message** | What the user typed |
| **C — Bot Response** | What the model replied |
| **D — Model Name** | Model used (e.g., `flan-t5-small`) |

---

## 🔄 Model Options

The project includes two model configurations you can switch between:

| Model | File | Size | Type | Best For |
|---|---|---|---|---|
| `google/flan-t5-small` | `app.py` | ~300 MB | Encoder-Decoder (Seq2Seq) | Fast Q&A, summarization, instructions |
| `TinyLlama/TinyLlama-1.1B-Chat-v1.0` | `llm.py` | ~1.1 GB | Decoder-only (Causal LM) | Conversational chat, roleplay |

To switch to TinyLlama, replace the import and calls in `app.py` with the functions defined in `llm.py`.

---

## 🔒 Security Notes

> ⚠️ **`credentials.json` must never be committed to a public repository.** It contains a private key that grants write access to your Google Sheets.

Make sure your `.gitignore` includes:

```
credentials.json
client_secret.json
*.json
```

---

## 🐛 Troubleshooting

| Problem | Solution |
|---|---|
| `FileNotFoundError: credentials.json` | Ensure `credentials.json` is in the project root directory |
| `403 PERMISSION_DENIED` on Sheets | Share the Google Sheet with your service account email address |
| Model download is slow / fails | Check your internet connection. The model is cached after the first download |
| `Sheet logging failed` warning | Non-fatal — the chat still works. Check your `SPREADSHEET_ID` and sheet sharing permissions |
| Out of memory error | Switch to `flan-t5-small` (the default) which is more CPU/RAM friendly |

---

## 📦 Dependencies (`requirements.txt`)

```
streamlit
torch
transformers
accelerate
```

Additional packages required at runtime (install with pip if missing):
```bash
pip install google-auth google-auth-oauthlib google-api-python-client
```

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Tarun Phogat**  
GitHub: [@TarunPh25](https://github.com/TarunPh25)
