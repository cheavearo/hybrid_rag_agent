import streamlit as st
import os
import numpy as np
import pandas as pd

from src.utility.utility import generate_response

#messages = "Hi"

import streamlit as st

st.set_page_config(
    page_title="Hybrid RAG Agent",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- FUTURISTIC 3D & GLASSMORPHIC CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&family=Inter:wght@400;500;600&display=swap');

    /* Global App Background with Ambient Glows */
    .stApp {
        background: radial-gradient(circle at 15% 15%, rgba(0, 240, 255, 0.12) 0%, transparent 40%),
                    radial-gradient(circle at 85% 85%, rgba(138, 43, 226, 0.15) 0%, transparent 45%),
                    linear-gradient(135deg, #070b19 0%, #0d1326 50%, #050811 100%);
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
    }

    /* Hide default Streamlit header/footer */
    #MainMenu, footer, header {
        visibility: hidden;
    }

    /* 3D Neon Header Container */
    .hero-box {
        background: rgba(15, 23, 42, 0.65);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(0, 240, 255, 0.25);
        border-radius: 20px;
        padding: 28px 32px;
        margin-bottom: 28px;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6),
                    0 0 25px rgba(0, 240, 255, 0.1),
                    inset 0 1px 0 rgba(255, 255, 255, 0.15);
        transform: perspective(1000px) rotateX(2deg);
        transition: transform 0.35s ease, box-shadow 0.35s ease;
    }

    .hero-box:hover {
        transform: perspective(1000px) rotateX(0deg) translateY(-4px);
        box-shadow: 0 25px 60px rgba(0, 0, 0, 0.7),
                    0 0 35px rgba(0, 240, 255, 0.25),
                    inset 0 1px 0 rgba(255, 255, 255, 0.25);
    }

    .hero-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.3rem;
        font-weight: 800;
        margin: 0;
        background: linear-gradient(90deg, #00f0ff, #7c3aed, #ff00c8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        filter: drop-shadow(0 0 12px rgba(0, 240, 255, 0.35));
    }

    .hero-subtitle {
        color: #94a3b8;
        font-size: 0.95rem;
        margin-top: 8px;
        margin-bottom: 0;
    }

    .status-badge {
        display: inline-block;
        margin-top: 14px;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.05em;
        color: #00f0ff;
        background: rgba(0, 240, 255, 0.1);
        border: 1px solid rgba(0, 240, 255, 0.35);
    }

    /* 3D Glassmorphic Chat Message Cards */
    [data-testid="stChatMessage"] {
        background: rgba(20, 29, 53, 0.55);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 16px 20px;
        margin-bottom: 16px;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45),
                    inset 0 1px 0 rgba(255, 255, 255, 0.12);
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
    }

    [data-testid="stChatMessage"]:hover {
        transform: translateY(-3px) scale(1.01);
        border-color: rgba(0, 240, 255, 0.4);
        box-shadow: 0 16px 36px rgba(0, 0, 0, 0.6),
                    0 0 20px rgba(0, 240, 255, 0.15);
    }

    /* Distinct Neon Border Accent for User vs Assistant */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background: rgba(38, 22, 66, 0.55);
        border-left: 3px solid #ff00c8;
    }

    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
        border-left: 3px solid #00f0ff;
    }

    /* Chat Text Contrast */
    [data-testid="stChatMessageContent"] p,
    [data-testid="stChatMessageContent"] li {
        color: #f1f5f9 !important;
        line-height: 1.6;
    }

    /* Floating 3D Chat Input Bar & Bottom Wrapper */
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div,
    [data-testid="stBottomBlockContainer"] {
        background: transparent !important;
        background-color: transparent !important;
    }

    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background: rgba(15, 23, 42, 0.9) !important;
        background-color: rgba(15, 23, 42, 0.9) !important;
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        border: 1px solid rgba(0, 240, 255, 0.35) !important;
        border-radius: 16px !important;
        box-shadow: 0 10px 35px rgba(0, 0, 0, 0.6),
                    0 0 20px rgba(0, 240, 255, 0.12) !important;
    }

    [data-testid="stChatInput"] textarea {
        color: #f8fafc !important;
        caret-color: #00f0ff !important;
        background: transparent !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #94a3b8 !important;
        opacity: 1 !important;
    }

    [data-testid="stChatInput"] button {
        background: linear-gradient(135deg, #00f0ff, #7c3aed) !important;
        border-radius: 10px !important;
        color: #ffffff !important;
        border: none !important;
    }
</style>

<div class="hero-box">
    <h1 class="hero-title">Hybrid RAG Agent</h1>
    <p class="hero-subtitle">Hybrid RAG system combining semantic search and BM25 search for effective retrieval.</p>
    <span class="status-badge">● NEURAL ENGINE ONLINE</span>
</div>
""", unsafe_allow_html=True)



if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role":"assistant", "content":"How can I help you?"}]


for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Ask Your Hybrid RAG Assistant"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        response = generate_response(prompt)
        st.write(response)

    st.session_state.messages.append({"role": "assistant", "content": response})

