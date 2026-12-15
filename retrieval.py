
import os

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def create_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def load_vectorstore(video_id):
    embeddings = create_embeddings()

    vectorstore_path = os.path.join("vectorstore", video_id)

    if not os.path.exists(vectorstore_path):
        raise FileNotFoundError(
            f"Vector store not found for video ID: {video_id}"
        )

    vectorstore = FAISS.load_local(
        vectorstore_path,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore


def retrieve_documents(vectorstore, question, k=4):
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )

    relevant_docs = retriever.invoke(question)

    return relevant_docs
