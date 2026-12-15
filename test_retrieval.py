
from retrieval import load_vectorstore, retrieve_documents

video_id = "dQw4w9WgXcQ"

vectorstore = load_vectorstore(video_id)

question = "What is this video about?"

docs = retrieve_documents(vectorstore, question)

print("Retrieved documents:", len(docs))

for i, doc in enumerate(docs, 1):
    print(f"\n--- Document {i} ---")
    print(doc.page_content)
