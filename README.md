# 🧠 Mental Health Wellness Support Bot

A Streamlit-based AI web application powered by RAG (Retrieval-Augmented Generation) that offers compassionate mental health support using real-world, research-backed content from the **CAPS Getting Unstuck Workbook**. Designed with love to assist users in reducing anxiety, calming their minds, and staying mentally resilient — one gentle click at a time 💚

---

## 🚀 Features

### 🗨️ AI-Powered Mental Health Support (RAG-based)
- Users can type personal mental health-related queries.
- Uses **HuggingFace Embeddings + ChromaDB + LangChain** to retrieve answers from a PDF workbook.
- Built with a RAG pipeline to ensure contextual, reliable responses.

### 🌟 Motivation Corner
- One-click **motivational quote generator** with rotating inspiring lines.
- Designed to uplift users instantly when they feel down.

### 🧘‍♀️ Mood Tracker
- Allows users to select their current mood from:  
  _Happy, Sad, Angry, Anxious, Exhausted, Calm_.
- Offers personalized **tips, affirmations, jokes, or quotes** based on the selected mood.

### 📞 Mental Health Helplines in India
- Displays a list of verified helpline numbers for immediate support.
- Acts as a real-world lifeline within a digital space.

### ❓ Query Corner – Ask What Matters Most
- Dropdown with **10 frequently asked mental health questions**.
- Uses the same RAG engine to provide concise, research-backed answers from the workbook.

### 🌬️ Breathing Exercise Guide
- Calming explanation about why breathing helps mental health.
- Includes a 10-second breathing timer to encourage mindful pauses.

### ✨ Final Quote of Encouragement
- A beautifully styled motivational quote with author attribution.
- Serves as a soothing closure to every session.

---

## 🧩 Tech Stack

- **Frontend**: Streamlit
- **AI Backbone**: HuggingFace Embeddings, FAISS, LangChain
- **RAG Pipeline**: Custom PDF ingest, vector store querying
- **Frameworks/Libraries**:
  - `streamlit`
  - `langchain`
  - `pypdf`
  - `faiss-cpu`
  - `sentence-transformers`
  - `tiktoken`
  - `openai` *(optional if used)*

---

## 🗂️ Project Structure

mental-wellness-bot/ 
│ 
├── app.py                 # Streamlit web app (RAG based features)
├── main.py                # Loads and indexes the PDF using LangChain 
├── unstuck_workbook.pdf   # Sourcedocument used for RAG Q&A(CAPS Workbook) 
├── faiss_index/           # Folder containing saved vector database 
├── README.md              # Documentation for setup and project overview

---

## ▶️ How to Run the Project

## 📦 Installation Instructions

To run this project, follow these steps:

1. **Clone the repository** or download it as a ZIP.
2. **Open the terminal** (Command Prompt or PowerShell) and navigate to the project folder:
   ```bash
   cd mental_health_wellness_bot

### 🔧Step 1: Create and activate a virtual environment
python -m venv venv                # Create virtual environment
.\venv\Scripts\activate            # Activate it (Windows)

  Step 2: Install dependencies
```bash
pip install -r requirements.txt

Or manually:

pip install streamlit langchain pypdf faiss-cpu sentence-transformers tiktoken

🏗️ Step 3: Run the PDF loader (if not already done)

python main.py

This creates a FAISS index from your PDF and saves it.

🌐 Step 4: Launch the app

streamlit run app.py

---

💡 Inspiration Behind the Project

This project is a tribute to mental wellness, emotional healing, and AI for good. Built with empathy and technology combined, it aims to be a quiet companion in moments of anxiety, confusion, or exhaustion.


---

👩‍💻 Developed By

S E SNEHA
NeuroSpark-AI Internship
[LinkedIn](https://linkedin.com/in/snehaelango-736744357)
