import os
import importlib
import streamlit as st
from dotenv import load_dotenv

chain_module = importlib.import_module("5_chain")

load_dotenv()
try:
    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
    if "SUPADATA_API_KEY" in st.secrets:
        os.environ["SUPADATA_API_KEY"] = st.secrets["SUPADATA_API_KEY"]
except Exception:
    pass

st.set_page_config(page_title="Chat with YouTube", page_icon="🎥", layout="centered")
st.title("🎥 Chat with YouTube Video")

with st.sidebar:
    st.header("Settings")
    language = st.selectbox("Response Language", ["English", "Hindi"])

tab_url, tab_paste = st.tabs(["🔗 From YouTube URL", "📋 Paste Transcript"])

with tab_url:
    video_url = st.text_input(
        "Enter YouTube Video URL or ID:",
        placeholder="https://www.youtube.com/watch?v=Gfr50f6ZBvo",
    )
    if st.button("Index Video", type="primary"):
        if video_url:
            with st.spinner("Fetching transcript..."):
                try:
                    st.session_state.main_chain = chain_module.create_rag_chain(
                        video_url, language=language
                    )
                    st.session_state.video_url = (
                        video_url
                        if video_url.startswith("http")
                        else f"https://www.youtube.com/watch?v={video_url}"
                    )
                    st.session_state.chat_history = []
                    st.success("Ready! Ask your question below.")
                except Exception as e:
                    st.warning(
                        f"Could not fetch URL automatically ({e}). "
                        "Use the **📋 Paste Transcript** tab to paste it directly."
                    )

with tab_paste:
    pasted_transcript = st.text_area("Paste English or Hindi Transcript:", height=180)
    if st.button("Index Pasted Transcript", type="primary"):
        if pasted_transcript.strip():
            with st.spinner("Indexing transcript..."):
                try:
                    st.session_state.main_chain = chain_module.create_rag_chain_from_text(
                        pasted_transcript, language=language
                    )
                    st.session_state.chat_history = []
                    st.success("Ready! Ask your question below.")
                except Exception as e:
                    st.error(f"Error: {e}")

if "video_url" in st.session_state:
    st.video(st.session_state.video_url)

if "chat_history" in st.session_state:
    for role, text in st.session_state.chat_history:
        with st.chat_message(role):
            st.markdown(text)

if user_question := st.chat_input("Ask a question about the video..."):
    if "main_chain" not in st.session_state:
        st.warning("Please index a YouTube video or paste a transcript first.")
    else:
        st.session_state.chat_history.append(("user", user_question))
        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = st.session_state.main_chain.invoke(user_question)
                st.markdown(answer)
        st.session_state.chat_history.append(("assistant", answer))