import streamlit as st
import pandas as pd
import numpy as np
import pickle


# Hide sidebar completely
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)


st.set_page_config(page_title="My App", layout="wide")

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


# POPULAR PICKS

st.markdown("""
<style>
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


/* Cards */
.card {
    background-color: #161b22;
    padding: 14px 14px 16px 14px;
    border-radius: 16px;
    text-align: center;
    box-shadow: 0 6px 16px rgba(0,0,0,0.35);
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

/* Bigger image */
.card img {
    width: 100%;
    height: 260px;
    object-fit: contain;
    border-radius: 14px;
    margin: 0 0 14px 0;
    background-color: transparent;
    padding: 0;
    display: block;
    transition: transform 0.3s ease;
}


/* Title */
.card h4 {
    font-size: 17px;
    font-weight: 700;
    margin: 8px 0 6px 0;
    line-height: 1.35;
    height: 52px;
    overflow: hidden;
    text-overflow: ellipsis;
    text-align: center;
    color: #f9fafb;
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
}

.card:hover {
    border: 1px solid rgba(152,216,227,0.4);
}


.card:hover img {
    transform: scale(1.05);
}

/* Author */
.card p.author {
    font-size: 14px;
    color: #9ca3af;
    margin: 4px 0 8px 0;
    height: 20px;
    text-align: center;
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
}


/* Rating */
.card p.rating {
    font-size: 15px;
    margin: 0;
    text-align: center;
    color: #facc15;
    font-weight: 600;
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
}

</style>
""", unsafe_allow_html=True)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Popular Picks | BookRec", layout="wide")

# ---------------- LOAD POPULAR DATA ----------------
@st.cache_resource
def load_popular():
    popular_df = pickle.load(open("popular_df.pkl", "rb"))
    return popular_df

popular = load_popular()

def popular_picks(popular_df, top_n=50):
    return popular_df.head(top_n)

# ---------- HEADER ----------
st.markdown('<div class="main-title">🔥 POPULAR PICKS</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Hot picks from top readers ⭐</div>', unsafe_allow_html=True)
# ---------------- UI ----------------


top_books = popular_picks(popular, top_n=50)

cols = st.columns(5)

num_cols = 5
for i in range(0, 50, num_cols):
    cols = st.columns(num_cols, gap = "medium")
    for j, col in enumerate(cols):
        idx = i + j
        if idx < len(top_books):
            with col:
                row = top_books.iloc[idx]
                st.markdown("<div style='height: 18px;'></div>", unsafe_allow_html=True)
                title = row["Book-Title"]
                author = row["Book-Author"]
                image = row["Image-URL-M"]
                published = row["Publisher"]
                rating = round(row["avg-rating"], 2) if "avg-rating" in row and not pd.isna(row["avg-rating"]) else "N/A"

                st.markdown(
                    f"""
                    <div class="card">
                        <img src="{image}" />
                        <h4>{title}</h4>
                        <p class="author">{author}</p>
                        <p class="author">{published}</p>
                        <p class="rating">⭐ {rating}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
