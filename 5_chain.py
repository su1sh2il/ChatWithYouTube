import importlib
from operator import itemgetter
from langchain_core.runnables import RunnableParallel, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

indexing = importlib.import_module("1_indexing")
retrieval = importlib.import_module("2_retrieval")
augmentation = importlib.import_module("3_augmentation")
generation = importlib.import_module("4_generation")

SUMMARY_KEYWORDS = (
    "about", "summarize", "summary", "talking", "topic",
    "overview", "explain this video", "main point", "gist",
)


def create_rag_chain(video_input: str, transcript_lang: str | None = None):
    """Connects Indexing -> Retrieval -> Augmentation -> Generation with smart summary routing."""
    vector_store, full_transcript = indexing.build_index(video_input, language_code=transcript_lang)
    retriever = retrieval.get_retriever(vector_store)
    prompt = augmentation.get_prompt_template()
    llm = generation.get_llm()
    parser = StrOutputParser()

    def get_context(inputs: dict) -> str:
        question = inputs["question"].lower()
        if any(word in question for word in SUMMARY_KEYWORDS):
            return full_transcript[:14000]
        docs = retriever.invoke(inputs["question"])
        return augmentation.format_docs(docs)

    parallel_chain = RunnableParallel(
        {
            "context": RunnableLambda(get_context),
            "question": itemgetter("question"),
            "language_instruction": itemgetter("language_instruction"),
        }
    )

    main_chain = parallel_chain | prompt | llm | parser
    return main_chain