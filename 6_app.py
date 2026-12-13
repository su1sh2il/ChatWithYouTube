import os
import importlib
import streamlit as st
from dotenv import load_dotenv

chain_module = importlib.import_module("5_chain")

load_dotenv()
if "GROQ_API_KEY" in st.secrets:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]

st.set_page_config(page_title="Chat with YouTube", page_icon="🎥")
st.title("🎥 Chat with YouTube Video")

tab_url, tab_paste = st.tabs(["🔗 From YouTube URL", "📋 Paste Transcript (If Cloud IP Blocked)"])

with tab_url:
    video_url = st.text_input(
        "Enter YouTube Video URL or ID:",
        placeholder="https://www.youtube.com/watch?v=Gfr50f6ZBvo",
    )

    if st.button("Index Video"):
        if video_url:
            with st.spinner("Fetching transcript & building FAISS index..."):
                try:
                    st.session_state.main_chain = chain_module.create_rag_chain(video_url)
                    st.session_state.chat_history = []
                    st.success("Ready! Ask any question about the video below.")
                except Exception as e:
                    error_msg = str(e)
                    if "blocking requests" in error_msg or "IpBlocked" in error_msg or "RequestBlocked" in error_msg:
                        st.warning(
                            "YouTube blocked transcript fetching from this cloud server IP. "
                            "Switch to the **📋 Paste Transcript** tab above, paste the video's transcript, and click **Index Pasted Transcript**."
                        )
                    else:
                        st.error(f"Error: {error_msg}")

with tab_paste:
    st.caption(
        "On YouTube, open the video → click **...more** in the description → click **Show transcript** → copy & paste the text below."
    )
    pasted_transcript = st.text_area(
        "Paste Transcript Text:",
        height=200,
        placeholder="Paste the full YouTube transcript here...",
    )

    if st.button("Index Pasted Transcript"):
        if pasted_transcript.strip():
            with st.spinner("Building FAISS index from pasted transcript..."):
                try:
                    st.session_state.main_chain = chain_module.create_rag_chain_from_text(pasted_transcript)
                    st.session_state.chat_history = []
                    st.success("Ready! Ask any question about the transcript below.")
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please paste some transcript text first.")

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
            with st.spinner("Generating answer..."):
                answer = st.session_state.main_chain.invoke(user_question)
                st.markdown(answer)
        st.session_state.chat_history.append(("assistant", answer))