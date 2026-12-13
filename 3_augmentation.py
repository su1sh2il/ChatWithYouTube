from langchain_core.prompts import PromptTemplate


def get_prompt_template() -> PromptTemplate:
    """Returns a multilingual RAG prompt template with dynamic output language."""
    return PromptTemplate(
        template="""
      You are a helpful assistant analyzing a YouTube video transcript.
      Answer ONLY using the provided transcript excerpts below.
      If the user asks a broad question (like "what is talked about in this video" or "summarize"), synthesize the main topics covered in the provided excerpts.
      Only say you don't know if the excerpts contain zero relevant information for a specific factual question.
      Language instruction: {language_instruction}

      Transcript excerpts:
      {context}

      Question: {question}
    """,
        input_variables=["context", "question", "language_instruction"],
    )


def format_docs(retrieved_docs) -> str:
    """Joins retrieved document chunks into a single context string."""
    return "\n\n".join(doc.page_content for doc in retrieved_docs)