import streamlit as st

st.set_page_config(
    page_title="Cricbuzz Live Stats",
    page_icon="🏏",
    layout="wide"
)

st.title("🏏 Cricbuzz Live Stats Dashboard")
st.markdown("""
Welcome to **Cricbuzz Live Stats** – a Streamlit dashboard for cricket lovers.

Use the sidebar to explore:
- 📊 Live Matches
- 🏆 Top Player Stats
- 🗄️ SQL Query Results
- ✏️ CRUD Operations
""")
