
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def create_llm():
    groq_api_key = os.getenv("GROQ_API_KEY")

    if not groq_api_key:
        raise ValueError("GROQ_API_KEY is missing from .env file")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.2,
        api_key=groq_api_key
    )

    return llm


def generate_answer(formatted_prompt):
    llm = create_llm()

    response = llm.invoke(formatted_prompt)

    return response.content
