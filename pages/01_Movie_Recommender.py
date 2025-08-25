import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- Netflix-style CSS with frosted glass ---
st.markdown("""
<style>
body {
  background: linear-gradient(135deg, #1a001a 0%, #820000 100%);
}
.stApp {
  background: rgba(30, 0, 20, 0.35);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-radius: 22px;
  padding: 36px;
  box-shadow: 0 8px 40px 0 rgba(31,38,135,0.35);
  border: 1px solid rgba(255,255,255,0.12);
}
h1 {
  color: #e50914 !important;
  font-family: 'Montserrat', sans-serif;
  font-weight: 800;
  letter-spacing: 1px;
  margin-top: 18px;
}
.recommendation-header {
  color: #fff !important;
  font-size: 24px;
  font-weight: bold;
  margin-top: 20px;
  margin-bottom: 4px;
  letter-spacing: 2px;
}
.recommendation-item {
  color: #ffd700 !important;   /* gold for movie titles */
  font-size: 18px;
  font-weight: 500;
  margin-bottom: 10px;
}
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600&display=swap');
html, body, [class*="css"]  {
  font-family: 'Montserrat', sans-serif;
  color: #fff;
}
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("<h1>🎬 Movie Recommender</h1>", unsafe_allow_html=True)
st.markdown("<p style='font-size:18px;'>Select your favorite movie below to get smart recommendations!</p>", unsafe_allow_html=True)

# --- Data Loading ---
movies = pd.read_csv('movies.csv')

# --- Model Preparation ---
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies['genres'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
indices = pd.Series(movies.index, index=movies['title']).drop_duplicates()

def recommend_movies(title):
    if title not in indices:
        return []
    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:11]  # Get top 10 similar movies
    movie_indices = [i[0] for i in sim_scores]
    return movies['title'].iloc[movie_indices]

# --- Movie Selector ---
movie_selected = st.selectbox("Choose a movie:", movies['title'].values)

# --- Recommendations Output ---
if st.button("Show Recommendations"):
    recommendations = recommend_movies(movie_selected)
    if len(recommendations) == 0:
        st.warning("Sorry, no recommendations found.")
    else:
        st.markdown("<div class='recommendation-header'>Recommended Movies</div>", unsafe_allow_html=True)
        cols = st.columns(2)
        for i, movie in enumerate(recommendations):
            with cols[i % 2]:
                st.markdown(f"<div class='recommendation-item'>🍿 {movie}</div>", unsafe_allow_html=True)
