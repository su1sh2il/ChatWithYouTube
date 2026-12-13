import importlib
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

indexing = importlib.import_module("1_indexing")
chain_module = importlib.import_module("5_chain")

app = FastAPI(title="Chat with YouTube API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

CHAINS: dict[str, object] = {}


class VideoRequest(BaseModel):
    video_url: str
    transcript_lang: str | None = None


class ChatRequest(BaseModel):
    video_url: str
    question: str
    response_language: str = "Auto (Match Question)"


@app.post("/transcripts")
def list_transcripts(req: VideoRequest):
    try:
        return {"transcripts": indexing.get_available_transcripts(req.video_url)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/index")
def index_video(req: VideoRequest):
    try:
        video_id = indexing.extract_video_id(req.video_url)
        key = f"{video_id}:{req.transcript_lang}"
        if key not in CHAINS:
            CHAINS[key] = chain_module.create_rag_chain(
                req.video_url, transcript_lang=req.transcript_lang
            )
        return {"status": "indexed", "video_id": video_id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/chat")
def chat(req: ChatRequest):
    video_id = indexing.extract_video_id(req.video_url)
    matching_keys = [k for k in CHAINS if k.startswith(f"{video_id}:")]
    if not matching_keys:
        raise HTTPException(status_code=400, detail="Video not indexed yet.")

    chain = CHAINS[matching_keys[-1]]
    if req.response_language == "Auto (Match Question)":
        lang_instruction = "Respond in the exact same language as the user's question."
    else:
        lang_instruction = f"Respond strictly in {req.response_language}, regardless of the transcript's language."

    answer = chain.invoke(
        {"question": req.question, "language_instruction": lang_instruction}
    )
    return {"answer": answer}