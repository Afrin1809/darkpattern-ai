import streamlit as st
from backend.predict import analyze_text

st.set_page_config(page_title="DarkPatternAI", layout="centered")

st.title("🧠 DarkPatternAI")
st.subheader("Detect Manipulative UI Patterns")

text = st.text_area("Paste UI text, popup, button label:")

if st.button("Analyze"):
    if text.strip():
        result = analyze_text(text)

        st.success(f"Detected Pattern: {result['label']}")
        st.warning(f"Severity: {result['severity']}")
        st.info(f"Explanation: {result['explanation']}")
        st.caption(f"Detection Method: {result['method']}")
    else:
        st.error("Please enter some text")
