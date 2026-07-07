import streamlit as st
from utils.gemini import ask_gemini
from utils.prompts import SYSTEM_PROMPT
st.sidebar.title("🌐 AI Network Engineer")
st.sidebar.markdown("---")

st.title("📄 Cisco Configuration Analyzer")

uploaded_file = st.file_uploader(
    "Upload Cisco Configuration",
    type=["txt", "cfg"]
)

if uploaded_file:

    config = uploaded_file.read().decode()
    

    st.code(config)

    if st.button("Analyze Configuration"):

        prompt = f"""
{SYSTEM_PROMPT}

Analyze the following Cisco configuration.

Provide:

1. Summary
2. Errors
3. Security Issues
4. Best Practices
5. Suggestions

Configuration:

{config}
"""

        with st.spinner("Analyzing..."):
            answer = ask_gemini(prompt)

        st.markdown(answer)
        st.markdown("---")
st.caption("Developed by Khaja Bandenawaz | AI Network Engineer Pro")