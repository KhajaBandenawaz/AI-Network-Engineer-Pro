import streamlit as st

st.set_page_config(
    page_title="AI Network Engineer Pro",
    page_icon="🌐",
    layout="wide"
)

st.sidebar.title("🌐 AI Network Engineer")
st.sidebar.markdown("---")
col1, col2, col3 = st.columns([1,2,1])

with col2:
   st.image("assets/logo.png", width=180)
st.title("🌐 AI Network Engineer Pro")

st.subheader("AI-Powered Cisco Networking Assistant")

st.write("""
This application helps Network Engineers and CCNA/CCNP students with:

- Cisco Configuration Analysis
- Network Troubleshooting
- IPv4 Subnet Calculations
- Cisco IOS Command Generation
- AI Networking Assistant
""")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.success("🤖 AI Chat")
    st.write("Ask any CCNA / CCNP networking question.")

    st.success("📄 Config Analyzer")
    st.write("Analyze Cisco Router and Switch configurations.")

    st.success("🌐 Subnet Calculator")
    st.write("Calculate subnet details instantly.")

with col2:
    st.success("🛠 Network Troubleshooter")
    st.write("Diagnose network problems using AI.")

    st.success("⚙ Cisco Command Generator")
    st.write("Generate Cisco IOS commands automatically.")

    st.success("👨‍💻 About")
    st.write("Project information and technologies.")

st.markdown("---")

st.info("""
### 💻 Technologies Used

- Python
- Streamlit
- Google Gemini API
- Cisco CCNA & CCNP
- Artificial Intelligence
""")

st.markdown("---")


st.success("👨‍💻 Developed by Khaja Bandenawaz")

st.caption("AI Network Engineer Pro v1.0")