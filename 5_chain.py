import importlib
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

indexing = importlib.import_module("1_indexing")
retrieval = importlib.import_module("2_retrieval")
augmentation = importlib.import_module("3_augmentation")
generation = importlib.import_module("4_generation")


def _build_chain(vector_store, language: str = "English"):
    retriever = retrieval.get_retriever(vector_store)
    prompt = augmentation.get_prompt_template()
    llm = generation.get_llm()
    parser = StrOutputParser()

    parallel_chain = RunnableParallel(
        {
            "context": retriever | RunnableLambda(augmentation.format_docs),
            "question": RunnablePassthrough(),
            "language": lambda _: language,
        }
    )

    return parallel_chain | prompt | llm | parser


def create_rag_chain(video_input: str, language: str = "English"):
    vector_store = indexing.build_index(video_input)
    return _build_chain(vector_store, language=language)


def create_rag_chain_from_text(transcript: str, language: str = "English"):
    vector_store = indexing.build_index_from_text(transcript)
    return _build_chain(vector_store, language=language)