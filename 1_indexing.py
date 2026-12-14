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
    video_url = f"https://www.youtube.com/watch?v={video_id}"

    # 1. Try Supadata (100 free/mo)
    supadata_key = os.getenv("SUPADATA_API_KEY")
    if supadata_key:
        resp = requests.get(
            "https://api.supadata.ai/v1/transcript",
            params={"url": video_url, "text": "true"},
            headers={"x-api-key": supadata_key},
            timeout=30,
        )
        if resp.status_code == 200 and resp.json().get("content"):
            return build_index_from_text(resp.json()["content"])

    # 2. Try TranscriptAPI (100 free credits)
    transcript_api_key = os.getenv("TRANSCRIPT_API_KEY")
    if transcript_api_key:
        resp = requests.get(
            "https://transcriptapi.com/api/v2/youtube/transcript",
            params={"video_url": video_url, "format": "text"},
            headers={"Authorization": f"Bearer {transcript_api_key}"},
            timeout=30,
        )
        if resp.status_code == 200 and resp.json().get("transcript"):
            return build_index_from_text(resp.json()["transcript"])

    # 3. Fallback to direct fetch (works locally)
    try:
        ytt_api = YouTubeTranscriptApi()
        fetched = ytt_api.fetch(video_id, languages=["en", "hi"])
        transcript = " ".join(chunk["text"] for chunk in fetched.to_raw_data())
        return build_index_from_text(transcript)
    except (TranscriptsDisabled, NoTranscriptFound):
        raise ValueError("No English or Hindi captions found. Use the Paste Transcript tab.")