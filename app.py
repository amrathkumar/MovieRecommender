import streamlit as st
import pickle
import requests

def fetch_poster(title):
    response = requests.get(f'https://www.omdbapi.com/?t={title}&apikey=669b28fe')
    data = response.json()
    return data['Poster']

def recommend(mov):
    ref_idx = movie[movie["title"] == mov].index[0]
    dist = similarity[ref_idx]
    mov_list = sorted(list(enumerate(dist)),reverse = True , key = lambda x : x[1])[1:6]

    title_list = []
    poster_list = []

    for i in mov_list:
        title_list.append(movie.iloc[i[0]].title)
        poster_list.append(fetch_poster(movie.iloc[i[0]].title))

    return title_list, poster_list

col1, col2, col3 = st.columns(3)

st.markdown("""
<style>
div.stButton > button {
    background-color: #ff4b4b;
    color: white;
    font-size: 16px;
    font-weight: 600;
    padding: 10px 24px;
    border-radius: 10px;
    border: none;
    transition: 0.3s;
}
div.stButton > button:hover {
    background-color: #ff1e1e;
    transform: scale(1.05);
}
div.stButton > button:active {
    transform: scale(0.95);
}
.poster-card {
    background-color: #1e1e1e;
    padding: 12px;
    border-radius: 12px;
    text-align: center;
    color: white;
    height: 320px;              /* FIXED HEIGHT */
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.poster-card:hover {
    transform: scale(1.05);
    transition: 0.3s;
}
.poster-title {
    font-size: 16px;
    font-weight: 600;
    font-family: 'Poppins', sans-serif;  /* SAME FONT */
    height: 70px;                        /* FIX TITLE HEIGHT */
    overflow: hidden;
}

.poster-img {
    width: 100%;
    height: 200px;        /* FIX IMAGE SIZE */
    object-fit: cover;    /* KEEP PROPORTION */
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

def poster(title, img):
    st.markdown(f"""
        <div class="poster-card">
            <div class="poster-title">{title}</div>
            <img class="poster-img" src="{img}">
        </div>
    """, unsafe_allow_html=True)


st.title('Movie Recommendation System')

movie = pickle.load(open('movie.pkl', 'rb'))
movie_title = movie['title']
similarity = pickle.load(open('similarity.pkl', 'rb'))

selected_mov = st.selectbox(
    "Enter a movie title",
    movie_title
)
if st.button("Recommend"):
    title,poster_mov = recommend(selected_mov)
    col1, col2, col3, col4, col5 = st.columns(5)
    cols = [col1, col2, col3, col4, col5]

    for i in range(len(title)):
        with cols[i]:
            poster(title[i], poster_mov[i])


