import re
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def extract_video_id(url_or_id: str) -> str:
    """Extracts the 11-character YouTube video ID from a full URL or raw ID."""
    match = re.search(r"(?:v=|\/|youtu\.be\/)([0-9A-Za-z_-]{11})", url_or_id)
    if match:
        return match.group(1)
    return url_or_id.strip()


def get_available_transcripts(video_input: str) -> dict[str, str]:
    """Returns a mapping of display label -> language_code for all captions on the video."""
    video_id = extract_video_id(video_input)
    ytt_api = YouTubeTranscriptApi()
    try:
        transcript_list = ytt_api.list(video_id)
        options = {}
        for t in transcript_list:
            tag = " [Auto]" if t.is_generated else ""
            label = f"{t.language}{tag} ({t.language_code})"
            options[label] = t.language_code
        if not options:
            raise ValueError("No captions are available for this video.")
        return options
    except (TranscriptsDisabled, NoTranscriptFound):
        raise ValueError("Captions are disabled or unavailable for this video.")


def build_index(video_input: str, language_code: str | None = None) -> tuple[FAISS, str]:
    """Fetches transcript, builds a multilingual FAISS index, and returns (vector_store, full_transcript)."""
    video_id = extract_video_id(video_input)
    ytt_api = YouTubeTranscriptApi()

    try:
        if language_code:
            fetched = ytt_api.fetch(video_id, languages=[language_code])
        else:
            available = list(get_available_transcripts(video_id).values())
            preferred = ["en"] + [code for code in available if code != "en"]
            fetched = ytt_api.fetch(video_id, languages=preferred)

        raw_chunks = fetched.to_raw_data()
        transcript = " ".join(chunk["text"] for chunk in raw_chunks).strip()
    except (TranscriptsDisabled, NoTranscriptFound):
        raise ValueError("No captions are available for this video in the selected language.")

    if not transcript:
        raise ValueError("The fetched transcript is empty (e.g., music-only video).")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1500, chunk_overlap=150)
    chunks = splitter.create_documents([transcript])

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )
    vector_store = FAISS.from_documents(chunks, embeddings)
    return vector_store, transcript