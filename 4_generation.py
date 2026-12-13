import os
from dotenv import load_dotenv
from groq import Groq
from langchain_groq import ChatGroq

load_dotenv()


def get_available_groq_model() -> str:
    """Fetches an active chat model from your Groq account."""
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    models = [m.id for m in client.models.list().data]

    preferred = [
        "openai/gpt-oss-120b",
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant",
        "qwen/qwen3-32b",
        "meta-llama/llama-4-scout-17b-16e-instruct",
    ]
    for model_name in preferred:
        if model_name in models:
            return model_name

    for model_name in models:
        if "whisper" not in model_name and "guard" not in model_name:
            return model_name

    raise RuntimeError(f"No chat models found on your Groq account. Available: {models}")


def get_llm() -> ChatGroq:
    """Initializes the Groq chat model using an active model on your account."""
    model_name = get_available_groq_model()
    return ChatGroq(
        model=model_name,
        temperature=0.2,
    )