from langchain_core.prompts import PromptTemplate


def get_prompt_template() -> PromptTemplate:
    """Returns the RAG prompt template with a safe default language_instruction."""
    return PromptTemplate(
        template="""
      You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      {language_instruction}
      If the context is insufficient, just say you don't know.

      {context}
      Question: {question}
    """,
        input_variables=["context", "question"],
        partial_variables={"language_instruction": "Answer in English."},
    )


def format_docs(retrieved_docs) -> str:
    """Joins retrieved document chunks into a single context string."""
    return "\n\n".join(doc.page_content for doc in retrieved_docs)