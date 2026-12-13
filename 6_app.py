import os
import importlib
import streamlit as st
from dotenv import load_dotenv

chain_module = importlib.import_module("5_chain")
indexing_module = importlib.import_module("1_indexing")

load_dotenv()
try:
    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass

st.set_page_config(page_title="Chat with YouTube", page_icon="🎥", layout="centered")
st.title("🎥 Chat with YouTube Video (Multi-Language)")

RESPONSE_LANGUAGES = [
    "Auto (Match Question)",
    "English",
    "Hindi",
    "Bengali",
    "Tamil",
    "Telugu",
    "Marathi",
    "Spanish",
    "French",
    "German",
    "Arabic",
    "Japanese",
]

with st.sidebar:
    st.header("1. Video & Language Settings")
    video_url = st.text_input(
        "Paste YouTube URL or Video ID:",
        placeholder="Paste any YouTube video link here...",
    )

    if st.button("Check Available Transcripts"):
        if not video_url:
            st.warning("Please enter a YouTube URL or Video ID first.")
        else:
            with st.spinner("Checking available captions..."):
                try:
                    langs = indexing_module.get_available_transcripts(video_url)
                    st.session_state.available_transcripts = langs
                    st.session_state.checked_url = video_url
                    st.success(f"Found {len(langs)} transcript language(s)!")
                except Exception as e:
                    st.error(f"Error: {e}")

    if (
        "available_transcripts" in st.session_state
        and st.session_state.get("checked_url") == video_url
    ):
        selected_transcript_label = st.selectbox(
            "Select Video Transcript Language:",
            options=list(st.session_state.available_transcripts.keys()),
        )
        selected_lang_code = st.session_state.available_transcripts[selected_transcript_label]
    else:
        st.caption("Click 'Check Available Transcripts' to pick a caption track, or index directly using auto-detect.")
        selected_lang_code = None

    response_language = st.selectbox(
        "Select Answer Language:",
        options=RESPONSE_LANGUAGES,
        index=0,
    )

    if st.button("Index Video", type="primary"):
        if not video_url:
            st.warning("Please enter a YouTube URL or Video ID.")
        else:
            with st.spinner("Fetching transcript & building multilingual index..."):
                try:
                    st.session_state.main_chain = chain_module.create_rag_chain(
                        video_url,
                        transcript_lang=selected_lang_code,
                    )
                    st.session_state.video_id = indexing_module.extract_video_id(video_url)
                    st.session_state.chat_history = []
                    st.success("Video indexed! Ask your questions.")
                except Exception as e:
                    st.error(f"Error: {e}")

if "video_id" in st.session_state:
    st.video(f"https://www.youtube.com/watch?v={st.session_state.video_id}")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for role, text in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(text)

if user_question := st.chat_input("Ask a question about the video in any language..."):
    if "main_chain" not in st.session_state:
        st.warning("Please paste a YouTube URL in the sidebar and click 'Index Video' first.")
    else:
        st.session_state.chat_history.append(("user", user_question))
        with st.chat_message("user"):
            st.markdown(user_question)

        if response_language == "Auto (Match Question)":
            lang_instruction = "Respond in the exact same language as the user's question."
        else:
            lang_instruction = f"Respond strictly in {response_language}, regardless of the transcript's language."

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = st.session_state.main_chain.invoke(
                    {
                        "question": user_question,
                        "language_instruction": lang_instruction,
                    }
                )
                st.markdown(answer)
        st.session_state.chat_history.append(("assistant", answer))