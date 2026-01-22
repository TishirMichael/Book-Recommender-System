import streamlit as st
import pandas as pd
import numpy as np
import streamlit.components.v1 as components
import pickle



similar = pickle.load(open("pages/similarity1.pkl", "rb"))
pt = pickle.load(open("pages/pt.pkl", "rb"))
book = pickle.load(open("pages/book.pkl", "rb"))

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="My App", layout="wide")

#REMOVING EXTRA HEADER
st.markdown("""
<style>
/* Remove Streamlit's default top padding */
.block-container {
    padding-top: 1rem !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HIDE SIDEBAR ----------------
# Hide sidebar completely
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# ---------------- NAVBAR ----------------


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
    padding: 16px 14px 16px 14px;
    border-radius: 16px;
    text-align: center;
    box-shadow:  0 6px 16px rgba(0,0,0,0.35);
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    border: 1px solid rgba(255,255,255,0.04);
}

.card:hover {
    border: 1px solid rgba(152,216,227,0.4);
}


.card:hover img {
    transform: scale(1.05);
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
</style>
""", unsafe_allow_html=True)
#Page Config
st.set_page_config(page_title="Popular Picks | BookRec", layout="wide")
# ---------------- HERO SECTION ----------------
st.markdown('<div class="main-title">BOOK RECOMMENDATION SYSTEM</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Turn pages, not confusion — we pick the right book for you ❤️</div>', unsafe_allow_html=True)


# Defining Recommendation System
def recommend(book_name, n):

    # index fetch
    index = np.where(pt.index == book_name)[0][0]
    similar_items = sorted(list(enumerate(similar[index])), key=lambda x: x[1], reverse=True)[1: n+1]

    data = []
    for i in similar_items:
        items = []
        tem = book[book["Book-Title"] == pt.index[i[0]]]
        items.extend(list(tem.drop_duplicates("Book-Title")["Book-Title"].values))
        items.extend(list(tem.drop_duplicates("Book-Title")["Book-Author"].values))
        items.extend(list(tem.drop_duplicates("Book-Title")["Publisher"].values))
        items.extend(list(tem.drop_duplicates("Book-Title")["Image-URL-M"].values))

        data.append(items)

    return data

# ---------------- INPUT SECTION ----------------
col1, col2 = st.columns([2, 2])

with col2:
    num_recs = st.slider("📌 Number of recommendations", 1, 10, 5)

with col1:
    select_book = st.selectbox(
        "🎥 Select a Book",
        pt.index,
        index = None,
        placeholder="Select Book ...",
    )

recommend_clicked = st.button("✨ Recommend Books")
if recommend_clicked and select_book:

    results = recommend(select_book, num_recs)
    st.markdown("<div style='height: 18px;'></div>", unsafe_allow_html=True)
    if len(results) == 0:
        st.warning("This book is not available in recommendation database.")
    else:

        book_title = []
        book_author = []
        publisher = []
        img_url = []

        for item in results:
            book_title.append(item[0])
            book_author.append(item[1])
            publisher.append(item[2])
            img_url.append(item[3])

        # st.markdown("## ✨ Recommended Books")

        books_per_row = 5

        for row in range(0, len(book_title), books_per_row):
            st.markdown("<div style='display:flex; justify-content:center;'>", unsafe_allow_html=True)
            cols = st.columns(books_per_row, gap="medium")


            for i in range(books_per_row):
                idx = row + i
                if idx < len(book_title):
                    with cols[i]:
                        st.markdown(
                            f"""
                            <div class="card">
                                <img src="{img_url[idx]}" />
                                <h4>{book_title[idx]}</h4>
                                <p class="author"><strong>author:</strong> {book_author[idx]}</p>
                                <p class="author"><strong>Publisher:</strong> {publisher[idx]}</p>

                            </div>
                            """,
                unsafe_allow_html=True)
