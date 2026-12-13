import importlib
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

indexing = importlib.import_module("1_indexing")
retrieval = importlib.import_module("2_retrieval")
augmentation = importlib.import_module("3_augmentation")
generation = importlib.import_module("4_generation")


def _build_chain_from_vector_store(vector_store):
    """Connects Retrieval -> Augmentation -> Generation for a given FAISS vector store."""
    retriever = retrieval.get_retriever(vector_store)
    prompt = augmentation.get_prompt_template()
    llm = generation.get_llm()
    parser = StrOutputParser()

    parallel_chain = RunnableParallel(
        {
            "context": retriever | RunnableLambda(augmentation.format_docs),
            "question": RunnablePassthrough(),
        }
    )

    return parallel_chain | prompt | llm | parser


def create_rag_chain(video_input: str):
    """Builds the RAG chain directly from a YouTube video URL or ID."""
    vector_store = indexing.build_index(video_input)
    return _build_chain_from_vector_store(vector_store)


def create_rag_chain_from_text(transcript: str):
    """Builds the RAG chain from manually pasted transcript text."""
    vector_store = indexing.build_index_from_text(transcript)
    return _build_chain_from_vector_store(vector_store)