import os
import re
import requests
from functools import lru_cache
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:
    """Loads a multilingual embedding model supporting both English and Hindi transcripts."""
    return HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")


def extract_video_id(url_or_id: str) -> str:
    match = re.search(r"(?:v=|\/|youtu\.be\/)([0-9A-Za-z_-]{11})", url_or_id)
    if match:
        return match.group(1)
    return url_or_id.strip()


def build_index_from_text(transcript: str) -> FAISS:
    cleaned = transcript.strip()
    if not cleaned:
        raise ValueError("Transcript text cannot be empty.")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.create_documents([cleaned])
    return FAISS.from_documents(chunks, get_embeddings())


def build_index(video_input: str) -> FAISS:
    video_id = extract_video_id(video_input)
    supadata_key = os.getenv("SUPADATA_API_KEY")

    # 1. Try Supadata API first (bypasses Streamlit Cloud IP block)
    if supadata_key:
        resp = requests.get(
            "https://api.supadata.ai/v1/transcript",
            params={"url": f"https://www.youtube.com/watch?v={video_id}", "text": "true"},
            headers={"x-api-key": supadata_key},
            timeout=30,
        )
        if resp.status_code == 200:
            transcript = resp.json().get("content", "")
            if transcript:
                return build_index_from_text(transcript)

    # 2. Fallback to youtube-transcript-api for English or Hindi captions
    try:
        ytt_api = YouTubeTranscriptApi()
        fetched = ytt_api.fetch(video_id, languages=["en", "hi"])
        transcript_list = fetched.to_raw_data()
        transcript = " ".join(chunk["text"] for chunk in transcript_list)
        return build_index_from_text(transcript)
    except (TranscriptsDisabled, NoTranscriptFound):
        raise ValueError("No English or Hindi captions found for this video. Try pasting the transcript manually.")