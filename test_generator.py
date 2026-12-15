
from retrieval import load_vectorstore, retrieve_documents
from augmentation import augment_prompt
from generator import generate_answer

video_id = "dQw4w9WgXcQ"

vectorstore = load_vectorstore(video_id)

question = "What is this video about?"

docs = retrieve_documents(vectorstore, question)

formatted_prompt = augment_prompt(docs, question)

answer = generate_answer(formatted_prompt)

print("\nGenerated Answer:")
print(answer)
