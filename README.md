# 🎥 ChatWithYouTube — AI-Powered YouTube Video Assistant

\<p align="center">
&#x20; \<b>Ask questions. Understand videos. Get intelligent answers.\</b>
&#x20; \<br>
&#x20; An LLM-powered Retrieval-Augmented Generation (RAG) application
&#x20; that lets users interact with YouTube video transcripts using natural language.
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.11+-blue?logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Framework-LangChain-green](https://img.shields.io/badge/Framework-LangChain-green)" />
&#x20; \<img src="[https://img.shields.io/badge/Frontend-Streamlit-red?logo=streamlit](https://img.shields.io/badge/Frontend-Streamlit-red?logo=streamlit)" />
&#x20; \<img src="[https://img.shields.io/badge/LLM-Groq-orange](https://img.shields.io/badge/LLM-Groq-orange)" />
&#x20; \<img src="[https://img.shields.io/badge/Vector%20Database-FAISS-blueviolet](https://img.shields.io/badge/Vector%20Database-FAISS-blueviolet)" />
&#x20; \<img src="[https://img.shields.io/badge/Embeddings-Hugging%20Face-yellow](https://img.shields.io/badge/Embeddings-Hugging%20Face-yellow)" />
\</p>

---

## 🚀 Live Application

\<p align="center">
&#x20; \<a href="[https://chatwithyoutube-sjqbqmbdvykm44xuwfjjoz.streamlit.app/](https://chatwithyoutube-sjqbqmbdvykm44xuwfjjoz.streamlit.app/)">
&#x20;   \<img src="[https://img.shields.io/badge/🚀\_Live_Demo-Open_ChatWithYouTube-brightgreen?style=for-the-badge](https://img.shields.io/badge/🚀_Live_Demo-Open_ChatWithYouTube-brightgreen?style=for-the-badge)" />
&#x20; \</a>
\</p>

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

| Feature                   | Description                                       |
| ------------------------- | ------------------------------------------------- |
| 🎥 YouTube Integration    | Accepts YouTube video URLs                        |
| 📝 Transcript Extraction  | Retrieves transcripts using Supadata API          |
| 🔄 Fallback Mechanism     | Uses YouTubeTranscriptApi when Supadata fails     |
| ✂️ Text Chunking          | Splits transcripts into manageable chunks         |
| 🧠 Semantic Embeddings    | Uses Hugging Face sentence-transformer embeddings |
| ⚡ Vector Search           | Uses FAISS for similarity-based retrieval         |
| 🤖 AI Answer Generation   | Uses Groq-hosted LLM                              |
| 🔗 RAG Architecture       | Combines retrieval and generation                 |
| 🌐 Multilingual Responses | Supports English and Hindi answers                |
| 💬 Interactive Chat       | Allows multiple questions about the same video    |
| ☁️ Cloud Deployment       | Deployed using Streamlit Community Cloud          |

---

## 🏗️ System Architecture

The application follows a modular RAG architecture that separates transcript indexing, semantic retrieval, prompt augmentation, and LLM-based answer generation.

```mermaid
flowchart TB
    U(["👤 USER"]) --> UI["🖥️ STREAMLIT INTERFACE<br/>app.py"]

    UI --> LANG["🌐 Language Selection<br/>English / Hindi"]
    UI --> URL["🎥 YouTube Video URL"]

    URL --> IDX["⚙️ INDEXING PIPELINE<br/>indexing.py"]

    subgraph INGESTION["📥 VIDEO INGESTION & INDEXING"]
        IDX --> VID["Extract Video ID"]

        VID --> TRANS["Transcript Extraction"]

        TRANS --> SUP["Supadata API"]
        TRANS --> FALL["YouTubeTranscriptApi<br/>(Fallback)"]

        SUP --> CHUNK["✂️ Recursive Character<br/>Text Splitter"]
        FALL --> CHUNK

        CHUNK --> EMB["🧠 Hugging Face Embeddings<br/>all-MiniLM-L6-v2"]
        EMB --> DB[("⚡ FAISS Vector Store")]
    end

    Q["💬 USER QUESTION"] --> CHAIN["🔗 RAG ORCHESTRATION<br/>chain.py"]

    subgraph RETRIEVAL["🔎 RETRIEVAL & CONTEXT PREPARATION"]
        CHAIN --> RET["retrieval.py"]
        RET --> SEARCH["Similarity Search"]
        DB --> SEARCH
        SEARCH --> TOP["Top 4 Relevant<br/>Transcript Chunks"]
        TOP --> AUG["augmentation.py"]
        LANG --> AUG
        AUG --> PROMPT["Context + Question<br/>+ Selected Language"]
    end

    subgraph GENERATION["🤖 LLM ANSWER GENERATION"]
        PROMPT --> GEN["generator.py"]
        GEN --> LLM["Groq LLM<br/>GPT-OSS 120B"]
        LLM --> ANS["Context-Aware<br/>Generated Answer"]
    end

    ANS --> UI

    classDef user fill:#dbeafe,stroke:#2563eb,color:#172554,stroke-width:2px
    classDef interface fill:#ede9fe,stroke:#7c3aed,color:#3b0764,stroke-width:2px
    classDef ingestion fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:1.5px
    classDef retrieval fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:1.5px
    classDef generation fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:1.5px
    classDef database fill:#cffafe,stroke:#0891b2,color:#164e63,stroke-width:2px

    class U,Q user
    class UI,LANG,URL interface
    class IDX,VID,TRANS,SUP,FALL,CHUNK,EMB ingestion
    class DB database
    class CHAIN,RET,SEARCH,TOP,AUG,PROMPT retrieval
    class GEN,LLM,ANS generation
```

### Architecture Highlights

- **Ingestion:** Extracts video transcripts through Supadata with YouTubeTranscriptApi as a fallback.
- **Indexing:** Splits transcript content and generates semantic embeddings using Hugging Face.
- **Vector Storage:** Stores embeddings in FAISS for similarity-based retrieval.
- **Retrieval:** Finds the top 4 relevant transcript chunks for each question.
- **Augmentation:** Combines retrieved context, user question, and selected language.
- **Generation:** Uses Groq GPT-OSS 120B to generate context-aware responses.
- **Interface:** Displays conversational answers through Streamlit.

---

## ⚙️ Technology Stack

| Category             | Technology                     | Purpose                            |
| -------------------- | ------------------------------ | ---------------------------------- |
| Programming Language | Python                         | Application development            |
| Frontend             | Streamlit                      | Interactive web interface          |
| LLM Framework        | LangChain                      | Connecting RAG components          |
| LLM Provider         | Groq                           | AI response generation             |
| Language Model       | OpenAI GPT-OSS 120B            | Natural-language answer generation |
| Transcript API       | Supadata                       | YouTube transcript extraction      |
| Fallback API         | YouTubeTranscriptApi           | Alternative transcript retrieval   |
| Text Splitter        | RecursiveCharacterTextSplitter | Transcript chunking                |
| Embedding Model      | all-MiniLM-L6-v2               | Text embedding generation          |
| Embedding Provider   | Hugging Face                   | Semantic embeddings                |
| Vector Database      | FAISS                          | Similarity search                  |
| Deployment           | Streamlit Community Cloud      | Web application hosting            |
| Version Control      | Git & GitHub                   | Source code management             |

---

## 🔄 How the RAG Pipeline Works

The project consists of two major pipelines: **Indexing Pipeline** and **Question-Answering Pipeline**.

### 1. Indexing Pipeline

This pipeline processes the YouTube video before question answering.

| Step | Process               | Description                                            |
| ---- | --------------------- | ------------------------------------------------------ |
| 1    | Video ID Extraction   | Extracts the unique YouTube video ID                   |
| 2    | Transcript Extraction | Fetches transcript using Supadata                      |
| 3    | Fallback Extraction   | Tries YouTubeTranscriptApi if primary extraction fails |
| 4    | Text Splitting        | Divides transcript into smaller chunks                 |
| 5    | Embedding Generation  | Converts text chunks into numerical vectors            |
| 6    | Vector Indexing       | Creates a FAISS vector database                        |
| 7    | Persistence           | Saves the vector database for later retrieval          |

**Text splitting configuration:**

| Parameter       | Value                                  |
| --------------- | -------------------------------------- |
| Chunk Size      | 1000                                   |
| Chunk Overlap   | 200                                    |
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |

### 2. Question-Answering Pipeline

This pipeline processes user questions and generates answers.

| Step | Component           | Description                              |
| ---- | ------------------- | ---------------------------------------- |
| 1    | User Question       | Receives a natural-language question     |
| 2    | Embedding           | Converts the question into a vector      |
| 3    | Similarity Search   | Searches the FAISS database              |
| 4    | Retrieval           | Retrieves the top 4 relevant chunks      |
| 5    | Prompt Augmentation | Combines context, question, and language |
| 6    | LLM Processing      | Sends the augmented prompt to Groq       |
| 7    | Answer Generation   | Generates a context-aware response       |
| 8    | Output              | Displays the answer in Streamlit         |

### 🔁 End-to-End Workflow Diagram

```mermaid
flowchart TD
    START(["🚀 Start"]) --> INPUT["Enter YouTube Video URL"]
    INPUT --> EXTRACT["Extract Video ID"]

    EXTRACT --> API{"Transcript API Available?"}

    API -->|Yes| SUP["Fetch using Supadata"]
    API -->|No / Failure| FALL["Fallback to YouTubeTranscriptApi"]

    SUP --> CHECK{"Transcript Retrieved?"}
    FALL --> CHECK

    CHECK -->|No| ERROR["Display Transcript Error"]
    CHECK -->|Yes| SPLIT["Split Transcript into Chunks"]

    SPLIT --> EMB["Generate Hugging Face Embeddings"]
    EMB --> STORE[("Store Vectors in FAISS")]

    STORE --> QUESTION["User Enters a Question"]
    QUESTION --> QEMB["Generate Question Embedding"]
    QEMB --> SEARCH["FAISS Similarity Search"]
    SEARCH --> RETRIEVE["Retrieve Top 4 Relevant Chunks"]

    RETRIEVE --> PROMPT["Build Augmented Prompt"]
    LANG["Select English / Hindi"] --> PROMPT

    PROMPT --> GROQ["Groq GPT-OSS 120B"]
    GROQ --> ANSWER["Generate Context-Aware Answer"]
    ANSWER --> DISPLAY["Display Answer in Streamlit"]
    DISPLAY --> MORE{"Ask Another Question?"}

    MORE -->|Yes| QUESTION
    MORE -->|No| END(["End"])

    ERROR --> END

    classDef start fill:#dbeafe,stroke:#2563eb,color:#172554,stroke-width:2px
    classDef process fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef decision fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef storage fill:#cffafe,stroke:#0891b2,color:#164e63,stroke-width:2px
    classDef ai fill:#ffedd5,stroke:#ea580c,color:#7c2d12,stroke-width:2px
    classDef error fill:#fee2e2,stroke:#dc2626,color:#7f1d1d

    class START,END start
    class INPUT,EXTRACT,SUP,FALL,SPLIT,EMB,QUESTION,QEMB,SEARCH,RETRIEVE,PROMPT,DISPLAY,LANG process
    class API,CHECK,MORE decision
    class STORE storage
    class GROQ,ANSWER ai
    class ERROR error
```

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

![Video Input]\(c:\Users\Sushil Kumar\OneDrive\Pictures\Screenshots\स्क्रीनशॉट 2026-12-15 152559.png)

### 2. Language Selection

![Language Selector]\(c:\Users\Sushil Kumar\OneDrive\Pictures\Screenshots\स्क्रीनशॉट 2026-12-15 153001.png)

### 3. AI Chat Responses

![Chat Response]\(c:\Users\Sushil Kumar\OneDrive\Pictures\Screenshots\स्क्रीनशॉट 2026-12-15 153710.png)

---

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

\<p align="left">   \<a href="[https://github.com/su1sh2il](https://github.com/su1sh2il)">     \<img src="[https://img.shields.io/badge/GitHub-Visit%20Profile-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Visit%20Profile-181717?style=for-the-badge\&logo=github)" />   \</a>   \<a href="[https://www.linkedin.com/in/sushil-kumar-66765b421/](https://www.linkedin.com/in/sushil-kumar-66765b421/)">     \<img src="[https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge\&logo=linkedin)" />   \</a> \</p>

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

Contributions, suggestions, and feedback are welcome!

---

\<p align="center">
&#x20; \<b>Built with Python, LangChain, FAISS, Hugging Face, Groq and Streamlit.\</b>
&#x20; \<br>
&#x20; Made for exploring YouTube content through AI-powered conversations.
\</p>
