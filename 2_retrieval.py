from langchain_community.vectorstores import FAISS


def get_retriever(vector_store: FAISS):
    """Creates a similarity search retriever returning the top 8 relevant chunks."""
    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 6},
    )