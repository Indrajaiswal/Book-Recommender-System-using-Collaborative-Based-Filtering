import streamlit as st
import pickle
import numpy as np

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="Book Recommender System",
    page_icon="📚",
    layout="wide"
)

# -------------------------
# Load Data
# -------------------------
popular_df = pickle.load(open('models/popular.pkl', 'rb'))
pt = pickle.load(open('models/pt.pkl', 'rb'))
books = pickle.load(open('models/books.pkl', 'rb'))
similarity_scores = pickle.load(open('models/similarity_scores.pkl', 'rb'))

# -------------------------
# Recommendation Function
# -------------------------
def recommend(book_name):

    matches = np.where(pt.index == book_name)[0]

    if len(matches) == 0:
        return []

    index = matches[0]

    similar_items = sorted(
        list(enumerate(similarity_scores[index])),
        key=lambda x: x[1],
        reverse=True
    )[1:5]

    data = []

    for i in similar_items:

        temp_df = books[books['Book-Title'] == pt.index[i[0]]]

        title = temp_df.drop_duplicates('Book-Title')['Book-Title'].values[0]
        author = temp_df.drop_duplicates('Book-Title')['Book-Author'].values[0]
        image = temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values[0]

        # Get ratings information
        rating_info = popular_df[
            popular_df['Book-Title'] == title
        ]

        if len(rating_info) > 0:
            num_ratings = int(rating_info['num_ratings'].values[0])
            avg_rating = round(
                float(rating_info['avg_rating'].values[0]),
                2
            )
        else:
            num_ratings = "N/A"
            avg_rating = "N/A"

        data.append([
            title,
            author,
            image,
            num_ratings,
            avg_rating
        ])

    return data

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("📚 Navigation")

page = st.sidebar.radio(
    "Go To",
    ["Popular Books", "Recommend Books"]
)

# -------------------------
# Popular Books Page
# -------------------------
if page == "Popular Books":

    st.title("🔥 Top 50 Popular Books")
    st.subheader("📚 Most Popular Books Based on User Ratings")

    for i in range(0, len(popular_df), 4):

        cols = st.columns(4)

        for col_idx in range(4):

            if i + col_idx < len(popular_df):

                row = popular_df.iloc[i + col_idx]

                with cols[col_idx]:

                    st.image(
                        row['Image-URL-M'],
                        use_container_width=True
                    )

                    st.markdown(
                        f"**{row['Book-Title']}**"
                    )

                    st.write(
                        f"**Author:** {row['Book-Author']}"
                    )

                    st.write(
                        f"**Ratings:** {row['num_ratings']}"
                    )

                    st.write(
                        f"**Avg Rating:** {round(row['avg_rating'],2)}"
                    )

        st.divider()

# -------------------------
# Recommendation Page
# -------------------------
elif page == "Recommend Books":

    st.title("📖 Book Recommendation System")

    selected_book = st.selectbox(
    "🔍 Search or Select a Book",
    sorted(pt.index.tolist())
)

    if st.button("Recommend"):

        recommendations = recommend(selected_book)

        if len(recommendations) == 0:
            st.error("No recommendations found.")
        else:

            st.subheader(
                f"📚 Books Similar To: {selected_book}"
         )

            cols = st.columns(4)

        for idx, book in enumerate(recommendations):

           with cols[idx]:

            st.image(book[2], width=180)

            st.markdown(f"### {book[0]}")

            st.write(f"**Author:** {book[1]}")

            st.write(f"**Ratings:** {book[3]}")

            st.write(f"**Avg Rating:** {book[4]}") 