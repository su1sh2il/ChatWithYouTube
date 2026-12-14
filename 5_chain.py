import base64
import importlib
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

indexing = importlib.import_module("1_indexing")
retrieval = importlib.import_module("2_retrieval")
augmentation = importlib.import_module("3_augmentation")
generation = importlib.import_module("4_generation")


def _build_bundle(vector_store):
    """Returns both the standard text RAG chain and the retriever for multimodal queries."""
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
    text_chain = parallel_chain | prompt | llm | parser
    return {"chain": text_chain, "retriever": retriever}


def create_rag_chain(video_input: str):
    vector_store = indexing.build_index(video_input)
    return _build_bundle(vector_store)


def create_rag_chain_from_text(transcript: str):
    vector_store = indexing.build_index_from_text(transcript)
    return _build_bundle(vector_store)


def ask_question(rag_bundle: dict, question: str, image_bytes: bytes | None = None, mime_type: str = "image/jpeg", language: str = "English") -> str:
    """Answers text-only questions OR multimodal (image + transcript context) questions."""
    if image_bytes is None:
        return rag_bundle["chain"].invoke(question)

    # Retrieve relevant transcript context for the question
    docs = rag_bundle["retriever"].invoke(question)
    context_text = augmentation.format_docs(docs)

    b64_image = base64.b64encode(image_bytes).decode("utf-8")
    vision_llm = generation.get_vision_llm()

    message = HumanMessage(
        content=[
            {
                "type": "text",
                "text": (
                    f"You are a helpful multimodal assistant. Respond in {language}.\n"
                    "Use BOTH the provided YouTube video transcript context and the attached image/screenshot to answer the question accurately.\n\n"
                    f"Transcript Context:\n{context_text}\n\n"
                    f"Question: {question}"
                ),
            },
            {
                "type": "image_url",
                "image_url": {"url": f"data:{mime_type};base64,{b64_image}"},
            },
        ]
    )

    response = vision_llm.invoke([message])
    return response.content