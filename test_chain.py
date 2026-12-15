
from chain import create_rag_chain

video_id = "dQw4w9WgXcQ"

rag_chain = create_rag_chain(video_id)

question = "What is this video about?"

answer = rag_chain(question)

print("\nAnswer:")
print(answer)
