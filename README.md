# 🎥 ChatWithYouTube — AI-Powered YouTube Video Assistant

<p align="center">
  <b>Ask questions. Understand videos. Get intelligent answers.</b>
  <br>
  An LLM-powered Retrieval-Augmented Generation (RAG) application that lets users interact with YouTube video transcripts using natural language.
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

<p align="center">
  <a href="https://chatwithyoutube-sjqbqmbdvykm44xuwfjjoz.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_Live_Demo-Open_ChatWithYouTube-brightgreen?style=for-the-badge" />
  </a>
</p>

---

## 📌 Project Overview

ChatWithYouTube is an AI-powered application that allows users to interact with YouTube videos through natural language conversations.

Instead of watching an entire video to find specific information, users can simply provide a YouTube URL and ask questions about its content.

The application extracts the video's transcript, processes it into smaller chunks, converts those chunks into numerical embeddings, and stores them in a FAISS vector database.

When a user asks a question, the system retrieves the most relevant transcript segments and passes them to a Large Language Model (LLM) through a Retrieval-Augmented Generation (RAG) pipeline to generate a context-aware response.

The application supports both **English and Hindi** responses.

## 🎯 Problem Statement

YouTube contains a huge amount of educational and informational content. However, finding specific information within long videos can be time-consuming.

Traditional video consumption requires users to:
- Watch lengthy videos to locate specific information.
- Manually search through video content.
- Revisit videos to recall important concepts.
- Spend additional time extracting relevant information.

**Solution:** ChatWithYouTube simplifies video understanding by enabling users to ask questions directly about video transcripts and receive relevant, context-based answers.

## ✨ Key Features

- **YouTube Video Understanding:** Extracts and processes transcripts from YouTube videos.
- **AI-Powered Question Answering:** Allows users to ask natural language questions about video content.
- **Retrieval-Augmented Generation:** Combines semantic retrieval with LLM-based response generation.
- **Semantic Search:** Uses Hugging Face embeddings and FAISS for similarity-based retrieval.
- **Bilingual Responses:** Supports English and Hindi answer generation.
- **Transcript Extraction Fallback:** Uses Supadata API with YouTubeTranscriptApi as a fallback.
- **Context-Aware Responses:** Retrieves the most relevant transcript chunks before generating an answer.
- **Interactive Interface:** Provides a simple conversational experience through Streamlit.

---

## 🏗️ System Architecture

The application follows a modular RAG architecture, separating transcript indexing, semantic retrieval, prompt augmentation, and response generation.

```mermaid
flowchart TB
    U(["👤 User"])

    subgraph UI["🖥️ Presentation Layer"]
        A["Streamlit Application<br/>app.py"]
        B["YouTube URL + Language Selection"]
        Q["User Question"]
        R["Generated Answer"]
    end

    subgraph INDEX["📥 Indexing Pipeline"]
        C["Transcript Extraction"]
        D["Supadata API"]
        E["YouTubeTranscriptApi<br/>Fallback"]
        F["Text Splitting<br/>Chunk Size: 1000<br/>Overlap: 200"]
        G["Hugging Face<br/>Sentence Transformer Embeddings"]
        H[("FAISS Vector Store")]
    end

    subgraph RETRIEVAL["🔎 Retrieval Pipeline"]
        I["Question Embedding"]
        J["Similarity Search"]
        K["Top 4 Relevant Chunks"]
    end

    subgraph GENERATION["🧠 Generation Pipeline"]
        L["Prompt Augmentation<br/>Context + Question + Language"]
        M["Groq API<br/>GPT-OSS 120B"]
        N["Context-Aware Response"]
    end

    U --> A
    A --> B
    B --> C
    C --> D
    D -.->|If unavailable| E
    D --> F
    E --> F
    F --> G
    G --> H

    A --> Q
    Q --> I
    I --> J
    H --> J
    J --> K
    K --> L
    Q --> L
    L --> M
    M --> N
    N --> R
    R --> A

    classDef user fill:#172554,color:#fff,stroke:#3b82f6,stroke-width:2px
    classDef interface fill:#1e3a8a,color:#fff,stroke:#60a5fa,stroke-width:2px
    classDef ingestion fill:#064e3b,color:#fff,stroke:#34d399,stroke-width:2px
    classDef retrieval fill:#713f12,color:#fff,stroke:#fbbf24,stroke-width:2px
    classDef generation fill:#581c87,color:#fff,stroke:#c084fc,stroke-width:2px
    classDef database fill:#164e63,color:#fff,stroke:#22d3ee,stroke-width:2px

    class U user
    class A,B,Q,R interface
    class C,D,E,F,G ingestion
    class I,J,K retrieval
    class L,M,N generation
    class H database
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Streamlit (`app.py`) | User interface and interaction |
| Indexing (`indexing.py`) | Transcript extraction, text splitting, and indexing |
| Retrieval (`retrieval.py`) | Semantic similarity search using FAISS |
| Augmentation (`augmentation.py`) | Combines retrieved context with the user query |
| Generator (`generator.py`) | Generates responses using Groq LLM |
| Chain (`chain.py`) | Coordinates the complete RAG pipeline |
| FAISS | Stores and retrieves vector embeddings |
| Hugging Face | Generates text embeddings |
| Groq API | Provides LLM-based response generation |

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM Framework | LangChain |
| LLM Provider | Groq API |
| Language Model | OpenAI GPT-OSS 120B |
| Embedding Model | Sentence Transformers (`all-MiniLM-L6-v2`) |
| Embedding Platform | Hugging Face |
| Vector Database | FAISS |
| Transcript Extraction | Supadata API, YouTubeTranscriptApi |
| Text Processing | RecursiveCharacterTextSplitter |
| Deployment | Streamlit Community Cloud |
| Version Control | Git, GitHub |

---

## 🔄 How the RAG Pipeline Works

The application uses a Retrieval-Augmented Generation pipeline consisting of two major stages: **Document Indexing** and **Question Answering**.

### 1. Document Indexing

When a user submits a YouTube URL:

1. The application extracts the YouTube video information.
2. The transcript is retrieved using the Supadata API.
3. If transcript extraction through Supadata is unavailable, YouTubeTranscriptApi is used as a fallback.
4. The transcript is divided into smaller chunks using `RecursiveCharacterTextSplitter`.
5. Hugging Face Sentence Transformers convert the text chunks into numerical embeddings.
6. The embeddings are stored in a FAISS vector database.

### 2. Question Answering

When a user asks a question:

1. The question is converted into an embedding using the same embedding model.
2. FAISS performs similarity search against the stored transcript embeddings.
3. The top 4 most relevant chunks are retrieved.
4. The retrieved context, user question, and selected response language are combined into a prompt.
5. The prompt is passed to the Groq-hosted GPT-OSS 120B model.
6. The generated response is displayed in the Streamlit chat interface.

### ⚙️ RAG Workflow Diagram

```mermaid
flowchart TD
    A(["🎬 YouTube Video URL"]) --> B["Extract Video Transcript"]
    B --> C{"Transcript Available?"}

    C -->|Supadata| D["Supadata API"]
    C -->|Fallback| E["YouTubeTranscriptApi"]

    D --> F["Extracted Transcript"]
    E --> F

    F --> G["Text Chunking<br/>1000 Characters / 200 Overlap"]
    G --> H["Generate Embeddings<br/>Hugging Face"]
    H --> I[("FAISS Vector Database")]

    I --> J(["💬 User Asks a Question"])
    J --> K["Convert Question into Embedding"]
    K --> L["FAISS Similarity Search"]
    I --> L

    L --> M["Retrieve Top 4 Relevant Chunks"]
    M --> N["Build Augmented Prompt<br/>Context + Question + Language"]
    J --> N

    N --> O["Groq API<br/>GPT-OSS 120B"]
    O --> P["Generate Context-Aware Answer"]
    P --> Q(["✅ Display Answer in Streamlit"])

    classDef input fill:#172554,color:#fff,stroke:#3b82f6,stroke-width:2px
    classDef processing fill:#064e3b,color:#fff,stroke:#34d399,stroke-width:2px
    classDef retrieval fill:#713f12,color:#fff,stroke:#fbbf24,stroke-width:2px
    classDef generation fill:#581c87,color:#fff,stroke:#c084fc,stroke-width:2px
    classDef database fill:#164e63,color:#fff,stroke:#22d3ee,stroke-width:2px
    classDef output fill:#14532d,color:#fff,stroke:#4ade80,stroke-width:2px

    class A,J input
    class B,C,D,E,F,G,H processing
    class K,L,M retrieval
    class N,O,P generation
    class I database
    class Q output
```

### RAG Configuration

| Parameter | Value |
|---|---|
| Chunking Strategy | RecursiveCharacterTextSplitter |
| Chunk Size | 1000 |
| Chunk Overlap | 200 |
| Embedding Model | `sentence-transformers/all-MiniLM-L6-v2` |
| Vector Store | FAISS |
| Retrieval Strategy | Similarity Search |
| Retrieved Chunks | Top 4 |
| LLM Provider | Groq |
| Language Model | GPT-OSS 120B |
| Response Temperature | 0.2 |

---

## 📂 Project Structure

```text
ChatWithYouTube/
│
├── app.py                  # Streamlit frontend
├── indexing.py             # Transcript extraction and indexing
├── retrieval.py            # FAISS similarity search
├── augmentation.py         # Prompt construction
├── generator.py            # Groq LLM integration
├── chain.py                # RAG pipeline orchestration
│
├── requirements.txt        # Project dependencies
├── FLOW.txt                # Project workflow documentation
├── README.md               # Project documentation
├── .gitignore              # Git ignored files
├── .env                    # Environment variables (not committed)
│
└── vectorstore/             # Generated FAISS indexes (not committed)
```

### Module Responsibilities

- **app.py:** Handles the Streamlit interface, YouTube URL input, language selection, and chat interaction.
- **indexing.py:** Extracts video transcripts, splits text into chunks, generates embeddings, and creates the vector index.
- **retrieval.py:** Performs similarity search and retrieves relevant transcript chunks.
- **augmentation.py:** Constructs the augmented prompt using retrieved context and the user's question.
- **generator.py:** Connects to the Groq API and generates the final response.
- **chain.py:** Connects the individual modules into the complete RAG workflow.

---

## 💻 Installation and Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.11 or later
- Git
- Groq API Key
- Supadata API Key
- Hugging Face account/token (if required by your configuration)

### 1. Clone the Repository

```bash
git clone https://github.com/su1sh2il/ChatWithYouTube.git

cd ChatWithYouTube
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
SUPADATA_API_KEY=your_supadata_api_key
HF_TOKEN=your_huggingface_token
```

Replace the placeholder values with your actual API credentials.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🖱️ Application Workflow

1. Open the ChatWithYouTube application.
2. Paste a valid YouTube video URL.
3. Select the preferred response language: English or Hindi.
4. Submit the URL to process the video transcript.
5. Wait for the transcript extraction and indexing process to complete.
6. Enter a question related to the video.
7. Receive an AI-generated answer based on the retrieved transcript context.
8. Continue asking questions about the same video.

---

## 🧠 Core Concepts Demonstrated

This project demonstrates practical implementation of the following concepts:

- **Retrieval-Augmented Generation (RAG):** Grounding LLM responses using retrieved external context.
- **Large Language Models (LLMs):** Using Groq-hosted GPT-OSS 120B for response generation.
- **Text Embeddings:** Converting text into numerical vector representations.
- **Vector Similarity Search:** Retrieving semantically relevant content using FAISS.
- **Text Chunking:** Splitting long transcripts into manageable text segments.
- **Prompt Engineering:** Combining retrieved context, questions, and language instructions.
- **LangChain:** Building and orchestrating modular LLM application components.
- **API Integration:** Connecting transcript extraction and LLM services.
- **Streamlit:** Developing an interactive web application.

---

## 🔮 Future Improvements

- [ ] Add support for additional languages.
- [ ] Implement automatic video summarization.
- [ ] Display timestamps with retrieved answers.
- [ ] Add conversational memory for follow-up questions.
- [ ] Support multiple videos and YouTube playlists.
- [ ] Implement advanced reranking techniques.
- [ ] Explore hybrid search combining keyword and semantic retrieval.
- [ ] Extend RAG support to PDF and other document formats.
- [ ] Add improved error handling and retry mechanisms.
- [ ] Implement automated testing and performance monitoring.
- [ ] Explore persistent vector storage.

---

## ⚠️ Limitations

- Transcript extraction depends on transcript availability and external API accessibility.
- Videos without accessible transcripts cannot be processed through the current pipeline.
- Answer quality depends on the quality and completeness of the extracted transcript.
- LLM-generated responses may occasionally contain inaccurate information.
- Free-tier API services may impose rate limits or usage restrictions.
- Streamlit Community Cloud applications may experience inactivity-related sleep or startup delays.

---

## 📸 Application Screenshots

Add your application screenshots to an `assets/screenshots/` folder in the repository and reference them below.

```text
assets/
└── screenshots/
    ├── screenshot-1.png
    ├── screenshot-2.png
    └── screenshot-3.png
```

<p align="center">
  <img src="assets/screenshots/screenshot-1.png" width="85%" alt="ChatWithYouTube application interface" />
  <br><br>
  <img src="assets/screenshots/screenshot-2.png" width="85%" alt="ChatWithYouTube question answering interface" />
  <br><br>
  <img src="assets/screenshots/screenshot-3.png" width="85%" alt="ChatWithYouTube generated response" />
</p>

---

## 🔐 Security

- API keys and sensitive credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- API credentials should never be committed to a public repository.
- Users should follow the usage policies and rate limits of external APIs.

---

## 👨‍💻 Author

**Sushil Kumar**

M.Tech — Operations Research & Data Analytics  
Indian Institute of Technology, Kharagpur

**Areas of Interest:** Artificial Intelligence, Machine Learning, Deep Learning, Generative AI, Large Language Models, RAG Systems, Data Science, and MLOps.

---

## 🤝 Connect With Me

<p align="center">
  <a href="https://github.com/su1sh2il">
    <img src="https://img.shields.io/badge/GitHub-Visit%20Profile-181717?style=for-the-badge&logo=github" />
  </a>
  &nbsp;
  <a href="https://www.linkedin.com/in/sushil-kumar-66765b421/">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" />
  </a>
</p>

---

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub. Your support and feedback are appreciated!

<p align="center">
  <b>Ask less. Explore more. Understand every video with AI.</b>
  <br>
  Made with ❤️ using Python, LangChain, FAISS, Groq, and Streamlit.
</p>
