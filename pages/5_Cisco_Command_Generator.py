import streamlit as st
from utils.gemini import ask_gemini

st.set_page_config(
    page_title="Cisco Command Generator",
    page_icon="⚙️"
)
st.sidebar.title("🌐 AI Network Engineer")
st.sidebar.markdown("---")

st.title("⚙️ Cisco IOS Command Generator")

st.write("Describe what configuration you need, and the AI will generate Cisco IOS commands.")

request = st.text_area(
    "Enter your request",
    placeholder="Example: Configure VLAN 10 named SALES"
)

if st.button("Generate Commands"):

    if request.strip():

        prompt = f"""
You are an expert Cisco CCNP Network Engineer.

Generate only Cisco IOS CLI commands.

Requirements:

- Use Cisco IOS syntax.
- Add short comments explaining important commands.
- Format inside a code block.
- After the commands, explain briefly what they do.

User Request:

{request}
"""

        with st.spinner("Generating Cisco Commands..."):

            answer = ask_gemini(prompt)

        st.markdown(answer)
        st.markdown("---")
st.caption("Developed by Khaja Bandenawaz | AI Network Engineer Pro")