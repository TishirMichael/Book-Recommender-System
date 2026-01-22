import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="About | Book Recommendation System",
    page_icon="ℹ️",
    layout="wide"
)

# ---------------- REMOVE EXTRA TOP PADDING ----------------
st.markdown("""
<style>
.block-container {
    padding-top: 1rem !important;
}
</style>
""", unsafe_allow_html=True)

import streamlit as st

# HIDE SIDEBAR CODE
st.markdown(
    """
    <style>
    [data-testid="stSidebarNav"] {display: none;}
    </style>
    """,
    unsafe_allow_html=True
)


st.set_page_config(page_title="My App", layout="wide")

st.markdown("   ")
st.markdown("   ")
st.markdown("   ")
st.markdown("   ")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🏠 Home", use_container_width=True):
        st.switch_page("app.py")

with col2:
    if st.button("🎯 Recommendations", use_container_width=True):
        st.switch_page("pages/Recommend.py")

with col3:
    if st.button("ℹ️ About", use_container_width=True):
        st.switch_page("pages/About.py")

st.markdown("---")

# ---------------- GLOBAL + NAVBAR CSS ----------------
st.markdown("""
<style>
/* Hide sidebar */
[data-testid="stSidebar"] {
    display: none;
}

/* Background */
.stApp {
    background: radial-gradient(circle at top, #0f2027, #000000 60%);
}

/* Title */
.main-title {
    text-align: center;
    font-size: 3.5rem;
    font-weight: 800;
    color: #98d8e3;
    margin-bottom: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #a1a1aa;
    font-size: 1.1rem;
    margin-bottom: 40px;
}

/* Global */
body {
    background-color: #0e1117;
    color: white;
}

h1 {
    text-align: center;
    font-size: 40px;
}

.section {
    margin-top: 35px;
}

.section h3 {
    color: #7c3aed;
}

.section p {
    font-size: 17px;
    line-height: 1.7;
    color: #c9d1d9;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">ℹ️ ABOUT THIS PROJECT</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">An intelligent system to help you discover books you’ll love ❤️</div>', unsafe_allow_html=True)


# ---------------- CONTENT ----------------
st.markdown("<div class='about-container'>", unsafe_allow_html=True)



st.markdown("""
<div class="section">
    <h3>📚 Project Overview</h3>
    <p>
        This Book Recommendation System suggests books to users based on
        collaborative filtering techniques. It analyzes user–book interaction
        patterns to recommend books that similar users have liked.
    </p>
</div>

<div class="section">
    <h3>⚙️ How It Works</h3>
    <p>
        The system uses a user–item interaction matrix built from book ratings.
        Similarity between books is computed using cosine similarity, and the
        most relevant recommendations are shown to the user.
    </p>
</div>

<div class="section">
    <h3>🛠️ Technologies Used</h3>
    <p>
        • Python<br>
        • Pandas & NumPy<br>
        • Scikit-learn<br>
        • Streamlit
    </p>
</div>

<div class="section">
    <h3>🎯 Goal</h3>
    <p>
        The goal of this project is to demonstrate how real-world recommendation
        systems work, focusing on clean data processing, scalability, and user
        experience.
    </p>
</div>

<div class="section">
    <h3>👨‍💻 Author</h3>
    <p>
        Developed by <b>Tishir Raymond Michael</b><br>
        B.Tech + BS (IIT Madras)
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
