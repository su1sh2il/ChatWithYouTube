from langchain_core.prompts import PromptTemplate


def get_prompt_template() -> PromptTemplate:
    return PromptTemplate(
        template="""
      You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      Respond strictly in {language}.
      If the context is insufficient, just say you don't know in {language}.

      {context}
      Question: {question}
    """,
        input_variables=["context", "question"],
        partial_variables={"language": "English"},
    )


def format_docs(retrieved_docs) -> str:
    return "\n\n".join(doc.page_content for doc in retrieved_docs)