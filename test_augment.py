
from retrieval import load_vectorstore, retrieve_documents
from augmentation import augment_prompt

video_id = "dQw4w9WgXcQ"

vectorstore = load_vectorstore(video_id)

question = "What is this video about?"

docs = retrieve_documents(vectorstore, question)

formatted_prompt = augment_prompt(docs, question)

print(formatted_prompt.to_string())
