from langchain_groq import ChatGroq


def get_llm() -> ChatGroq:
    """Initializes Groq's GPT-OSS-120B model for fast English & Hindi generation."""
    return ChatGroq(model="openai/gpt-oss-120b", temperature=0.2)