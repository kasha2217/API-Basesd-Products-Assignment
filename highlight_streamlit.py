# highlight_streamlit.py
import streamlit as st
from flask_api.utils import highlight_matching_text, calculate_cosine_similarity

st.markdown("""
    <style>
        /* Global app background + text */
        .stApp {
            background-color: #ffffff;
            color: #000000 !important;
        }

        /* Headers, labels, markdown, metrics */
        h1, h2, h3, h4, h5, h6, p, label, span, div {
            color: #000000 !important;
        }

        /* Text inputs and text areas */
        textarea, .stTextInput > div > div > input, .stTextArea > div > div > textarea {
            background-color: #ffffff !important;
            color: #000000 !important;
            border: 1px solid #000000 !important;
            border-radius: 6px !important;
        }

        /* Buttons */
        button[kind="primary"], button {
            background-color: #007bff !important;
            color: #ffffff !important;
            border-radius: 5px !important;
            border: none !important;
        }

        button[kind="primary"]:hover, button:hover {
            background-color: #0056b3 !important;
        }

        /* Highlighted text */
        mark {
            background-color: #ffeb3b !important;
            color: #000000 !important;
            padding: 0 2px;
            border-radius: 3px;
        }

        /* Highlight box */
        .highlight-box {
            background-color: #fafafa !important;
            border: 1px solid #ccc !important;
            border-radius: 8px;
            padding: 10px;
        }
    </style>
""", unsafe_allow_html=True)

st.title("Highlighting Demo (no API)")

text1 = st.text_area("Text 1", height=200)
text2 = st.text_area("Text 2", height=200)

if st.button("Highlight"):
    sim = calculate_cosine_similarity(text1, text2)
    st.write(f"Cosine similarity: {sim:.4f}")

    h1, h2 = highlight_matching_text(text1, text2)

    st.markdown("**Text 1 (highlighted)**", unsafe_allow_html=True)
    st.markdown(f"<div style='background:#f8f8f8;padding:10px;border-radius:6px'>{h1}</div>", unsafe_allow_html=True)

    st.markdown("**Text 2 (highlighted)**", unsafe_allow_html=True)
    st.markdown(f"<div style='background:#f8f8f8;padding:10px;border-radius:6px'>{h2}</div>", unsafe_allow_html=True)
