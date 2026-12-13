import re
from functools import lru_cache
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:
    """Loads and caches the embedding model once in memory for fast indexing."""
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def extract_video_id(url_or_id: str) -> str:
    """Extracts the 11-character YouTube video ID from a full URL or raw ID."""
    match = re.search(r"(?:v=|\/|youtu\.be\/)([0-9A-Za-z_-]{11})", url_or_id)
    if match:
        return match.group(1)
    return url_or_id.strip()


def build_index_from_text(transcript: str) -> FAISS:
    """Splits a raw or pasted transcript into chunks and builds a FAISS vector store."""
    cleaned = transcript.strip()
    if not cleaned:
        raise ValueError("Transcript text cannot be empty.")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.create_documents([cleaned])

    embeddings = get_embeddings()
    return FAISS.from_documents(chunks, embeddings)


def build_index(video_input: str) -> FAISS:
    """Fetches transcript from YouTube, splits into chunks, and builds a FAISS vector store."""
    video_id = extract_video_id(video_input)

    try:
        ytt_api = YouTubeTranscriptApi()
        fetched = ytt_api.fetch(video_id, languages=["en"])
        transcript_list = fetched.to_raw_data()
        transcript = " ".join(chunk["text"] for chunk in transcript_list)
    except (TranscriptsDisabled, NoTranscriptFound):
        raise ValueError("No English captions are available for this video.")

    return build_index_from_text(transcript)