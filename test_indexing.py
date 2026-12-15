
from indexing import index_youtube_video

url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

vectorstore, chunks = index_youtube_video(url)

print("Total chunks:", len(chunks))
print("Indexing completed successfully!")
