import streamlit as st
from utils.gemini import ask_gemini
from utils.prompts import SYSTEM_PROMPT

st.set_page_config(
    page_title="Network Troubleshooter",
    page_icon="🛠️"
)
st.sidebar.title("🌐 AI Network Engineer")
st.sidebar.markdown("---")
st.title("🛠️ AI Network Troubleshooter")

problem = st.text_area(
    "Describe your network problem",
    placeholder="Example: PC1 cannot ping PC2"
)

if st.button("Diagnose Problem"):

    prompt = f"""
{SYSTEM_PROMPT}

You are an expert Cisco TAC Engineer.

Analyze the following networking problem.

Return the answer in this format:

## Possible Causes

## Verification Commands

## Troubleshooting Steps

## Expected Output

## Final Resolution

Problem:

{problem}
"""

    with st.spinner("Analyzing Network..."):
        answer = ask_gemini(prompt)

    st.markdown(answer)
    st.markdown("---")
st.caption("Developed by Khaja Bandenawaz | AI Network Engineer Pro")