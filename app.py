
import streamlit as st

from indexing import index_youtube_video, extract_video_id
from chain import create_rag_chain


st.set_page_config(
    page_title="ChatWithYouTube",
    page_icon="🎥",
    layout="wide"
)

st.title("🎥 ChatWithYouTube")
st.write("Ask questions about any YouTube video using AI.")

if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "video_id" not in st.session_state:
    st.session_state.video_id = None


# Language selection
language = st.selectbox(
    "🌐 Select Answer Language",
    ["English", "Hindi"],
    index=0
)

# YouTube URL input
video_url = st.text_input(
    "Enter YouTube Video URL",
    placeholder="https://www.youtube.com/watch?v=..."
)

if st.button("Process Video"):

    if not video_url.strip():
        st.warning("Please enter a YouTube URL.")

    else:
        try:
            with st.spinner("Processing video..."):

                vectorstore, chunks = index_youtube_video(video_url)

                video_id = extract_video_id(video_url)

                st.session_state.rag_chain = create_rag_chain(video_id)
                st.session_state.video_id = video_id
                st.session_state.messages = []

            st.success(
                f"Video processed successfully! "
                f"{len(chunks)} chunks created."
            )

        except Exception as e:
            st.error(f"Error processing video: {e}")


# Chat interface
if st.session_state.rag_chain:

    st.subheader("💬 Ask Questions")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Ask something about the video...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Generating answer..."):

                try:
                    answer = st.session_state.rag_chain(
                        question,
                        language
                    )

                    st.write(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Error: {e}")
