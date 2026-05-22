import streamlit as st
import pickle
import pandas as pd
import requests

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Movie Recommender", layout="wide")

# -------- STYLE --------
st.markdown("""
<style>
.stApp { background-color: #0e1117; }

/* Title */
.title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #ff4b4b;
}

/* Section */
.section {
    color: #00bfff;
    font-size: 24px;
    font-weight: 700;
}

/* Card */
.card {
    background: rgba(255,255,255,0.06);
    padding: 10px;
    border-radius: 12px;
    margin-top: 8px;
    color: white;
    text-align: center;
}

/* Button */
.stButton>button {
    background: #ff4b4b;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)

# -------- LOAD DATA --------
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

# -------- API KEY --------
API_KEY = "ef5ee85671695b8e6d572db5d82ee920"   

# -------- POSTER FUNCTION --------
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}"
        data = requests.get(url).json()

        if data.get('poster_path'):
            return "https://image.tmdb.org/t/p/w500" + data['poster_path']
        else:
            return "https://via.placeholder.com/300x450?text=No+Poster"

    except:
        return "https://via.placeholder.com/300x450?text=Error"

# -------- RECOMMEND FUNCTION --------
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    names = []
    posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id   
        names.append(movies.iloc[i[0]].title)
        posters.append(fetch_poster(movie_id))

    return names, posters

# -------- SIDEBAR --------
st.sidebar.markdown("## 📌 About")
st.sidebar.write("Select a movie and get similar recommendations instantly.")

st.sidebar.markdown("---")

st.sidebar.markdown("## 🍿 How it works")
st.sidebar.write("""
- Content similarity  
- Genre matching  
- Cast & keywords  
""")

st.sidebar.markdown("---")
st.sidebar.write("⭐ Made with ❤️")
st.sidebar.write("Streamlit + Machine Learning")

# -------- MAIN UI --------
st.markdown("<div class='title'>🎬 Movie Recommender System</div>", unsafe_allow_html=True)

selected_movie_name = st.selectbox(
    "🔍 Search or select a movie",
    movies['title'].values
)

# -------- BUTTON --------
if st.button("Recommend"):
    names, posters = recommend(selected_movie_name)

    st.markdown("<div class='section'>🎯 Recommended Movies</div>", unsafe_allow_html=True)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            short_title = (names[i][:20] + "...") if len(names[i]) > 20 else names[i]
            st.image(posters[i])

            # 🔥 show label if no poster
            if "No+Poster" in posters[i]:
                st.caption("No Poster Available")

            st.markdown(f"<div class='card'>{short_title}</div>", unsafe_allow_html=True)