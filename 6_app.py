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

st.set_page_config(page_title="Multimodal Chat with YouTube", page_icon="🎥")
st.title("🎥 Multimodal Chat with YouTube")

with st.sidebar:
    st.header("Settings & Visual Input")
    language = st.selectbox("Response Language", ["English", "Hindi", "Spanish", "French", "German"])
    uploaded_image = st.file_uploader(
        "Upload a Video Screenshot / Slide (Optional)",
        type=["png", "jpg", "jpeg", "webp"],
        help="Pause the YouTube video on a slide, diagram, or code snippet, take a screenshot, and upload it here to ask questions about it!",
    )
    if uploaded_image:
        st.image(uploaded_image, caption="Attached frame/image", use_container_width=True)

tab_url, tab_paste = st.tabs(["🔗 From YouTube URL", "📋 Paste Transcript"])

with tab_url:
    video_url = st.text_input(
        "Enter YouTube Video URL or ID:",
        placeholder="https://www.youtube.com/watch?v=Gfr50f6ZBvo",
    )
    if st.button("Index Video"):
        if video_url:
            with st.spinner("Fetching transcript & building multilingual FAISS index..."):
                try:
                    st.session_state.rag_bundle = chain_module.create_rag_chain(video_url)
                    st.session_state.video_url = video_url if video_url.startswith("http") else f"https://www.youtube.com/watch?v={video_url}"
                    st.session_state.chat_history = []
                    st.success("Ready! Ask text or image+text questions below.")
                except Exception as e:
                    st.warning(f"Could not fetch URL automatically ({e}). Switch to the **📋 Paste Transcript** tab to paste it directly.")

with tab_paste:
    pasted_transcript = st.text_area("Paste Transcript Text:", height=180)
    if st.button("Index Pasted Transcript"):
        if pasted_transcript.strip():
            with st.spinner("Building FAISS index..."):
                try:
                    st.session_state.rag_bundle = chain_module.create_rag_chain_from_text(pasted_transcript)
                    st.session_state.chat_history = []
                    st.success("Ready! Ask text or image+text questions below.")
                except Exception as e:
                    st.error(f"Error: {e}")

if "video_url" in st.session_state:
    st.video(st.session_state.video_url)

if "chat_history" in st.session_state:
    for role, text in st.session_state.chat_history:
        with st.chat_message(role):
            st.markdown(text)

if user_question := st.chat_input("Ask about the video or uploaded screenshot..."):
    if "rag_bundle" not in st.session_state:
        st.warning("Please index a YouTube video or paste a transcript first.")
    else:
        st.session_state.chat_history.append(("user", user_question))
        with st.chat_message("user"):
            st.markdown(user_question)
            if uploaded_image:
                st.caption(f"📎 Attached image: {uploaded_image.name}")

        with st.chat_message("assistant"):
            with st.spinner("Analyzing transcript & visuals..."):
                img_bytes = uploaded_image.getvalue() if uploaded_image else None
                mime = uploaded_image.type if uploaded_image else "image/jpeg"
                answer = chain_module.ask_question(
                    st.session_state.rag_bundle,
                    user_question,
                    image_bytes=img_bytes,
                    mime_type=mime,
                    language=language,
                )
                st.markdown(answer)
        st.session_state.chat_history.append(("assistant", answer))