
from langchain_core.prompts import ChatPromptTemplate


def format_documents(docs):
    return "\n\n".join(
        doc.page_content for doc in docs
    )


def create_prompt():
    return ChatPromptTemplate.from_template(
        """
        You are a helpful YouTube video assistant.

        Answer using only the provided transcript context.

        If the answer is unavailable in the transcript,
        clearly mention that.

        Generate the complete answer in {language}.
        Do not switch to another language.

        Transcript Context:
        {context}

        User Question:
        {question}

        Answer:
        """
    )


def augment_prompt(docs, question, language="English"):
    context = format_documents(docs)

    prompt = create_prompt()

    return prompt.invoke({
        "context": context,
        "question": question,
        "language": language
    })
