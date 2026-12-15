
import os
import re
import requests

from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


load_dotenv()

SUPADATA_API_KEY = os.getenv("SUPADATA_API_KEY")


# 1. Extract YouTube Video ID
def extract_video_id(url):

    pattern = (
        r"(?:youtube\.com/(?:watch\?v=|embed/|shorts/)|"
        r"youtu\.be/)([a-zA-Z0-9_-]{11})"
    )

    match = re.search(pattern, url)

    if not match:
        raise ValueError("Invalid YouTube URL")

    return match.group(1)


# 2. Fetch transcript using Supadata
def get_transcript_supadata(video_url):

    if not SUPADATA_API_KEY:
        raise ValueError("SUPADATA_API_KEY is missing")

    endpoint = "https://api.supadata.ai/v1/transcript"

    headers = {
        "x-api-key": SUPADATA_API_KEY
    }

    params = {
        "url": video_url,
        "text": "true"
    }

    response = requests.get(
        endpoint,
        headers=headers,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    if isinstance(data.get("content"), str):
        transcript = data["content"]

    elif isinstance(data.get("content"), list):
        transcript = " ".join(
            item["text"]
            for item in data["content"]
            if isinstance(item, dict) and item.get("text")
        )

    else:
        raise ValueError("Transcript not found in Supadata response")

    if not transcript.strip():
        raise ValueError("Empty transcript received")

    return transcript


# 3. Local fallback using YouTubeTranscriptApi
def get_transcript_youtube(video_id):

    api = YouTubeTranscriptApi()

    transcript = api.fetch(
        video_id,
        languages=["en", "hi"]
    )

    return " ".join(
        item.text for item in transcript
    )


# 4. Get transcript
def get_transcript(video_url):

    video_id = extract_video_id(video_url)

    try:
        print("Fetching transcript using Supadata...")

        transcript = get_transcript_supadata(video_url)

        print("Supadata transcript retrieved successfully.")

    except Exception as e:

        print(f"Supadata failed: {e}")
        print("Trying YouTubeTranscriptApi fallback...")

        try:
            transcript = get_transcript_youtube(video_id)

        except Exception as fallback_error:
            raise RuntimeError(
                f"Transcript extraction failed: {fallback_error}"
            )

    return transcript, video_id


# 5. Split transcript into chunks
def split_transcript(transcript, video_id):

    document = Document(
        page_content=transcript,
        metadata={"video_id": video_id}
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents([document])

    return chunks


# 6. Create Hugging Face embeddings
def create_embeddings():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


# 7. Create and save FAISS vector database
def create_vectorstore(chunks, video_id):

    embeddings = create_embeddings()

    vectorstore = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    save_path = os.path.join("vectorstore", video_id)

    os.makedirs("vectorstore", exist_ok=True)

    vectorstore.save_local(save_path)

    return vectorstore


# 8. Complete indexing pipeline
def index_youtube_video(video_url):

    transcript, video_id = get_transcript(video_url)

    chunks = split_transcript(
        transcript,
        video_id
    )

    vectorstore = create_vectorstore(
        chunks,
        video_id
    )

    return vectorstore, chunks
