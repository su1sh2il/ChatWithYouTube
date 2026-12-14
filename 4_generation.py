from langchain_groq import ChatGroq


def get_llm() -> ChatGroq:
    """Fast text generation model for transcript-only questions."""
    return ChatGroq(model="openai/gpt-oss-120b", temperature=0.2)


def get_vision_llm() -> ChatGroq:
    """Multimodal vision+text model on Groq for analyzing video screenshots/slides."""
    return ChatGroq(model="qwen/qwen3.8-27b", temperature=0.2)