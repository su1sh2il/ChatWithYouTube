
from retrieval import load_vectorstore, retrieve_documents
from augmentation import augment_prompt
from generator import create_llm


def create_rag_chain(video_id):
    vectorstore = load_vectorstore(video_id)
    llm = create_llm()

    def rag_pipeline(question, language="English"):

        docs = retrieve_documents(vectorstore, question)

        formatted_prompt = augment_prompt(
            docs,
            question,
            language
        )

        response = llm.invoke(formatted_prompt)

        return response.content

    return rag_pipeline
