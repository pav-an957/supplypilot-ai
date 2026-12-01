import streamlit as st

st.set_page_config(
    page_title="SupplyPilot AI",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

pages = {
    "Supply Chain Intelligence": [
        st.Page(
            "executive_dashboard.py",
            title="Control Tower",
            icon="📊",
            default=True
        ),
        st.Page(
            "app.py",
            title="AI Planner",
            icon="🤖"
        ),
        st.Page(
            "advanced_app.py",
            title="Operations Center",
            icon="🌐"
        ),
    ],
    "AI Research & Evaluation": [
        st.Page(
            "model_lab.py",
            title="Model Lab",
            icon="🧠"
        ),
        st.Page(
            "rag_app.py",
            title="Knowledge Lab",
            icon="📚"
        ),
        st.Page(
            "evaluation_app.py",
            title="Evaluation Lab",
            icon="📈"
        ),
    ],
}

with st.sidebar:
    st.markdown("# SupplyPilot AI")
    st.caption("Supply Chain Intelligence Platform")
    st.divider()

navigation = st.navigation(pages)
navigation.run()