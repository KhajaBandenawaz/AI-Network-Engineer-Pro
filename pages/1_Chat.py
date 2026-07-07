import streamlit as st
from utils.gemini import ask_gemini
from utils.prompts import SYSTEM_PROMPT

st.set_page_config(
    page_title="AI Network Chat",
    page_icon="🤖"
)
st.sidebar.title("🌐 AI Network Engineer")
st.sidebar.markdown("---")
st.title("🤖 AI Network Engineer")

# Initialize search history
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar
#st.sidebar.header("📜 Recent Searches")
st.sidebar.title("🌐 AI Network Engineer")

st.sidebar.markdown("---")

st.sidebar.subheader("📜 Recent Searches")

# Show last 10 searches
for item in reversed(st.session_state.history[-10:]):
    st.sidebar.write("• " + item)

question = st.text_input(
    "Ask a CCNA / Networking Question"
)

if st.button("Ask AI"):

    if question.strip() != "":

        # Save search history
        st.session_state.history.append(question)

        prompt = f"""
{SYSTEM_PROMPT}

Question:

{question}
"""

        with st.spinner("Thinking..."):

            answer = ask_gemini(prompt)

        st.markdown(answer)
        st.sidebar.markdown("---")
st.sidebar.caption("Developed by")
st.sidebar.caption("Khaja Bandenawaz")
st.markdown("---")
st.caption("Developed by Khaja Bandenawaz | AI Network Engineer Pro")