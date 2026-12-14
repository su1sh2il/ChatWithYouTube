import os
import re
import requests
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.retrievers import TFIDFRetriever


def extract_video_id(url_or_id: str) -> str:
    """Extracts the 11-character YouTube video ID from a URL or raw ID."""
    match = re.search(r"(?:v=|\/|youtu\.be\/)([0-9A-Za-z_-]{11})", url_or_id)
    if match:
        return match.group(1)
    return url_or_id.strip()


def build_retriever_from_text(transcript: str) -> TFIDFRetriever:
    """Splits transcript into chunks and returns a fast, lightweight retriever."""
    cleaned = transcript.strip()
    if not cleaned:
        raise ValueError("Transcript text cannot be empty.")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.create_documents([cleaned])
    return TFIDFRetriever.from_documents(chunks, k=4)


def build_retriever(video_input: str) -> TFIDFRetriever:
    """Fetches English or Hindi transcript (via Supadata on cloud, direct locally) and builds retriever."""
    video_id = extract_video_id(video_input)
    supadata_key = os.getenv("SUPADATA_API_KEY")

    # 1. Supadata API (bypasses Streamlit Cloud IP blocking)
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
                return build_retriever_from_text(transcript)

    # 2. Direct YouTube fallback (works locally; supports English & Hindi)
    try:
        ytt_api = YouTubeTranscriptApi()
        fetched = ytt_api.fetch(video_id, languages=["en", "hi"])
        transcript = " ".join(chunk["text"] for chunk in fetched.to_raw_data())
        return build_retriever_from_text(transcript)
    except (TranscriptsDisabled, NoTranscriptFound):
        raise ValueError("No English or Hindi captions found for this video.")