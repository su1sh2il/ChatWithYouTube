
# 🎥 ChatWithYouTube — AI-Powered YouTube Video Assistant

<p align="center">
  <b>Ask questions. Understand videos. Get intelligent answers.</b>
  <br>
  An LLM-powered Retrieval-Augmented Generation (RAG) application
  that lets users interact with YouTube video transcripts using natural language.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Framework-LangChain-green" />
  <img src="https://img.shields.io/badge/Frontend-Streamlit-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/LLM-Groq-orange" />
  <img src="https://img.shields.io/badge/Vector%20Database-FAISS-blueviolet" />
  <img src="https://img.shields.io/badge/Embeddings-Hugging%20Face-yellow" />
</p>

---

## 🚀 Live Application

**Live Demo:** (https://chatwithyoutube-sjqbqmbdvykm44xuwfjjoz.streamlit.app/)

**GitHub Repository:** [ChatWithYouTube](https://github.com/su1sh2il/ChatWithYouTube)

---

## 📌 Project Overview

ChatWithYouTube is an AI-powered application that allows users to ask questions about YouTube videos and receive context-aware answers directly from their transcripts.

Instead of manually watching an entire video to find specific information, users can simply provide a YouTube URL, process its transcript, and interact with the video through a conversational interface.

The application implements a **Retrieval-Augmented Generation (RAG)** pipeline using LangChain, FAISS, Hugging Face embeddings, and Groq LLM.

It currently supports two answer languages:

- 🇬🇧 English
- 🇮🇳 Hindi

### 🎯 Problem Statement

Watching lengthy YouTube videos to extract specific information can be time-consuming.

Traditional LLMs may not have access to the contents of a particular video.

This project addresses these challenges by:
- Extracting YouTube video transcripts.
- Converting transcript text into searchable embeddings.
- Retrieving relevant information based on user questions.
- Generating answers using an LLM with retrieved context.
- Supporting multilingual answer generation.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🎥 YouTube Integration | Accepts YouTube video URLs |
| 📝 Transcript Extraction | Retrieves transcripts using Supadata API |
| 🔄 Fallback Mechanism | Uses YouTubeTranscriptApi when Supadata fails |
| ✂️ Text Chunking | Splits transcripts into manageable chunks |
| 🧠 Semantic Embeddings | Uses Hugging Face sentence-transformer embeddings |
| ⚡ Vector Search | Uses FAISS for similarity-based retrieval |
| 🤖 AI Answer Generation | Uses Groq-hosted LLM |
| 🔗 RAG Architecture | Combines retrieval and generation |
| 🌐 Multilingual Responses | Supports English and Hindi answers |
| 💬 Interactive Chat | Allows multiple questions about the same video |
| ☁️ Cloud Deployment | Designed for Streamlit Community Cloud |

---

## 🏗️ System Architecture

```text
                  USER
                   |
                   v
          STREAMLIT INTERFACE
                   |
          +--------+--------+
          |                 |
          v                 v
    Select Language    YouTube URL
    English / Hindi         |
                            v
                     INDEXING PIPELINE
                       indexing.py
                            |
                            v
                   Extract Video ID
                            |
                            v
                  Transcript Extraction
                    /             \
                   v               v
              Supadata       YouTubeTranscriptApi
                   \               /
                    \             /
                            |
                            v
                     Text Chunking
                            |
                            v
                  Hugging Face Embeddings
                            |
                            v
                     FAISS Vector Store
                            |
                            v
                     USER QUESTION
                            |
                            v
                     chain.py
                            |
                            v
                    retrieval.py
                            |
                            v
                  Similarity Search
                            |
                            v
                 Relevant Transcript Chunks
                            |
                            v
                  augmentation.py
                            |
                            v
                Context + Question + Language
                            |
                            v
                    generator.py
                            |
                            v
                       GROQ LLM
                            |
                            v
                    Generated Answer
                            |
                            v
                  STREAMLIT CHAT UI
```

---

## ⚙️ Technology Stack

| Category | Technology | Purpose |
|---|---|---|
| Programming Language | Python | Application development |
| Frontend | Streamlit | Interactive web interface |
| LLM Framework | LangChain | Connecting RAG components |
| LLM Provider | Groq | AI response generation |
| Language Model | OpenAI GPT-OSS 120B | Natural-language answer generation |
| Transcript API | Supadata | YouTube transcript extraction |
| Fallback API | YouTubeTranscriptApi | Alternative transcript retrieval |
| Text Splitter | RecursiveCharacterTextSplitter | Transcript chunking |
| Embedding Model | all-MiniLM-L6-v2 | Text embedding generation |
| Embedding Provider | Hugging Face | Semantic embeddings |
| Vector Database | FAISS | Similarity search |
| Deployment | Streamlit Community Cloud | Web application hosting |
| Version Control | Git & GitHub | Source code management |

---

## 🔄 How the RAG Pipeline Works

The project consists of two major pipelines.

### 1. Indexing Pipeline

This pipeline processes the YouTube video before question answering.

| Step | Process | Description |
|---|---|---|
| 1 | Video ID Extraction | Extracts the unique YouTube video ID |
| 2 | Transcript Extraction | Fetches transcript using Supadata |
| 3 | Fallback Extraction | Tries YouTubeTranscriptApi if primary extraction fails |
| 4 | Text Splitting | Divides transcript into smaller chunks |
| 5 | Embedding Generation | Converts text chunks into numerical vectors |
| 6 | Vector Indexing | Creates a FAISS vector database |
| 7 | Persistence | Saves the vector database for later retrieval |

**Text splitting configuration:**

| Parameter | Value |
|---|---|
| Chunk Size | 1000 |
| Chunk Overlap | 200 |
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |

### 2. Question-Answering Pipeline

This pipeline processes user questions and generates answers.

| Step | Component | Description |
|---|---|---|
| 1 | User Question | Receives a natural-language question |
| 2 | Embedding | Converts the question into a vector |
| 3 | Similarity Search | Searches the FAISS database |
| 4 | Retrieval | Retrieves the top 4 relevant chunks |
| 5 | Prompt Augmentation | Combines context, question, and language |
| 6 | LLM Processing | Sends the augmented prompt to Groq |
| 7 | Answer Generation | Generates a context-aware response |
| 8 | Output | Displays the answer in Streamlit |

---

## 📂 Project Structure

```text
ChatWithYouTube/
│
├── app.py                  # Streamlit frontend
│
├── indexing.py             # Transcript extraction and indexing
├── retrieval.py            # FAISS similarity search
├── augmentation.py         # Prompt construction
├── generator.py            # Groq LLM integration
├── chain.py                # RAG pipeline orchestration
│
├── requirements.txt        # Project dependencies
├── FLOW.txt                # Detailed project workflow
├── README.md               # Project documentation
├── .gitignore              # Git ignored files
├── .env                    # API keys (not committed)
│
└── vectorstore/             # Generated FAISS indexes (not committed)
```

---

## 🛠️ Installation and Setup

### Prerequisites

- Python 3.11 or later
- Git
- Groq API key
- Supadata API key
- Hugging Face account/token (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/su1sh2il/ChatWithYouTube.git

cd ChatWithYouTube
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
SUPADATA_API_KEY=your_supadata_api_key
HF_TOKEN=your_huggingface_token
```

Never upload your `.env` file or expose API keys publicly.

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit in your browser.

---

## 🖥️ Application Workflow

1. Open the ChatWithYouTube application.
2. Select your preferred answer language: English or Hindi.
3. Enter a valid YouTube video URL.
4. Click **Process Video**.
5. Wait for transcript extraction and vector indexing.
6. Enter your question in the chat interface.
7. Receive an AI-generated answer based on retrieved transcript context.
8. Ask additional questions about the same video.

---

## 🧠 Core Concepts Demonstrated

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Large Language Model (LLM) integration
- Semantic search
- Text embeddings
- Vector databases
- Document loading and text splitting
- Prompt engineering
- LangChain component integration
- API integration and fallback handling
- Multilingual response generation
- Streamlit application development
- Environment variable and API key management

---

## 🔮 Future Improvements

- [ ] Support additional languages.
- [ ] Add video summarization.
- [ ] Add timestamp-based answers with transcript references.
- [ ] Add conversation memory.
- [ ] Support playlist processing.
- [ ] Improve retrieval with reranking.
- [ ] Add hybrid search (keyword + semantic search).
- [ ] Add support for PDF and document-based RAG.
- [ ] Improve error handling and API retry mechanisms.
- [ ] Add automated testing and monitoring.
- [ ] Optimize cloud deployment and persistent vector storage.

---

## ⚠️ Limitations

- Transcript extraction depends on video availability and transcript access.
- Some videos may not provide accessible transcripts.
- Answer quality depends on transcript quality and retrieval relevance.
- LLM responses may occasionally be inaccurate.
- Free hosting services may sleep after inactivity.
- API usage is subject to provider rate limits and quotas.

---

## 📸 Application Screenshots

### 1. YouTube Video Input
![Video Input](c:\Users\Sushil Kumar\OneDrive\Pictures\Screenshots\स्क्रीनशॉट 2026-12-15 152559.png)

### 2. Language Selection
![Language Selector](c:\Users\Sushil Kumar\OneDrive\Pictures\Screenshots\स्क्रीनशॉट 2026-12-15 153001.png)

### 3. AI Chat Responses
![Chat Response](c:\Users\Sushil Kumar\OneDrive\Pictures\Screenshots\स्क्रीनशॉट 2026-12-15 153710.png)

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded using `.gitignore`.
- API credentials should never be committed to GitHub.
- Cloud deployments should use platform-managed secrets.

---

## 👨‍💻 Author

**Sushil Kumar**

M.Tech — Operations Research & Data Analytics  
Indian Institute of Technology (IIT) Kharagpur

**Areas of Interest:**
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Large Language Models
- Retrieval-Augmented Generation
- Data Science
- MLOps

### Connect With Me

- GitHub: [su1sh2il](https://github.com/su1sh2il)
- LinkedIn: [Sushil Kumar](https://www.linkedin.com/in/sushil-kumar-66765b421/)

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

Contributions, suggestions, and feedback are welcome!

---

<p align="center">
  <b>Built with Python, LangChain, FAISS, Hugging Face, Groq and Streamlit.</b>
  <br>
  Made for exploring YouTube content through AI-powered conversations.
</p>
