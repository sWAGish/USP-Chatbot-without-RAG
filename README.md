# 🤖 USP Chatbot (Without RAG)

This is a lightweight, local GPT-powered chatbot designed for answering product-specific queries from USP Polymers LLP. The chatbot is built using Flask, OpenAI GPT API, and supports conversational memory, voice input/output, and PDF-based context awareness — but **without Retrieval-Augmented Generation (RAG)**.

---

## 📁 Project Structure

```
Chatbot/
├── app.py                  # Main Flask backend
├── chatbot_api.py          # GPT-based response logic (OpenAI API)
├── embed_and_upload.py     # Optional: Prepares vector embeddings if used
├── static/
│   └── style.css           # Optional: Styles for frontend
├── templates/
│   └── chat.html           # Frontend UI for interacting with the chatbot
├── .env                    # (Not pushed) Stores API keys securely
├── requirements.txt        # Python dependencies
└── README.md               # You are here
```

---

## 🚀 Features

- ✅ **GPT-4o / GPT-4 API-based responses**
- ✅ **Chat memory support** (short-term)
- ✅ **Voice input** via microphone
- ✅ **Voice output** using TTS
- ✅ **Image upload support** (if using GPT-4o Vision)
- ❌ **No RAG / Vector DB** (static PDF context)
- 🔒 **Secure API handling** via `.env`

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/sWAGish/USP-Chatbot-without-RAG.git
cd USP-Chatbot-without-RAG
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables

Create a `.env` file and add your OpenAI API Key:

```env
OPENAI_API_KEY=your-key-here
```

Ensure `.env` is added to `.gitignore`.

### 5. Run the App

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

---

## 📦 API Keys Required

- **OpenAI API Key** (for GPT-4 / GPT-4o)
- Optional: Google Speech/Voice APIs for advanced voice support

---

## 🛡️ Security Notes

- DO NOT commit `.env` or keys to GitHub.
- GitHub will block pushes if it detects secrets.
- Use `git-filter-repo` to clean sensitive history.

---

## 🧠 Future Upgrades (Optional)

- Add RAG (e.g., via `LangChain + FAISS`)
- Supabase or Pinecone vector store
- Web crawler for dynamic context
- Role-based chatbot responses
