import importlib
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

indexing = importlib.import_module("1_indexing")
retrieval = importlib.import_module("2_retrieval")
augmentation = importlib.import_module("3_augmentation")
generation = importlib.import_module("4_generation")


def _build_chain(retriever_obj, language: str = "English"):
    retriever = retrieval.get_retriever(retriever_obj)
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
    retriever_obj = indexing.build_retriever(video_input)
    return _build_chain(retriever_obj, language=language)


def create_rag_chain_from_text(transcript: str, language: str = "English"):
    retriever_obj = indexing.build_retriever_from_text(transcript)
    return _build_chain(retriever_obj, language=language)