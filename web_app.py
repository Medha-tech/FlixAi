import pickle
import streamlit as st
import requests
from difflib import get_close_matches
import os

# Load TMDB API key from environment variable
api_key = os.getenv("TMDB_API_KEY")

if not api_key:
    st.error("TMDB API key not found. Please set TMDB_API_KEY environment variable.")
    st.stop()


def fetch_movie_details(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    response = requests.get(url)

    if response.status_code != 200:
        return {
            "poster": "https://via.placeholder.com/500x750?text=No+Poster",
            "overview": "Overview not available.",
            "rating": "N/A"
        }

    data = response.json()
    poster_path = data.get("poster_path")

    return {
        "poster": f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else "https://via.placeholder.com/500x750?text=No+Poster",
        "overview": data.get("overview", "Overview not available."),
        "rating": data.get("vote_average", "N/A")
    }


def recommend_all_with_title_like(title_input):
    matches = movies[movies['title'].str.contains(title_input, case=False, na=False)]
    details = []

    for _, row in matches.iterrows():
        movie_id = row['id']
        movie_info = fetch_movie_details(movie_id)
        details.append((row['title'], movie_info['poster'], movie_info['overview'], movie_info['rating']))

    return details[:5]


def fuzzy_find_and_display_all(movie_name):
    fuzzy_titles = get_close_matches(movie_name, movies['title'].values, n=5, cutoff=0.5)
    details = []

    for title in fuzzy_titles:
        row = movies[movies['title'] == title]
        if not row.empty:
            movie_id = row.iloc[0]['id']
            movie_info = fetch_movie_details(movie_id)
            details.append((title, movie_info['poster'], movie_info['overview'], movie_info['rating']))

    return details


# SAFE cross-platform file loading
with open("data/movies.pkl", "rb") as f:
    movies = pickle.load(f)

with open("data/similarity.pkl", "rb") as f:
    similarity = pickle.load(f)


# Streamlit UI
st.set_page_config(page_title="FlixAi - Movie Recommender", layout="wide")
st.title("🎬 FlixAi - Movie Recommendation System")
st.write("Type a movie name to get recommendations")

movie_input = st.text_input("Movie Name (e.g. Spider-Man, Batman)")
match_mode = st.radio("Recommendation Mode", ["🎯 Title-Based Match", "🔍 Similar Content"])

if st.button("Show Recommendation"):
    if not movie_input.strip():
        st.warning("Please enter a movie name.")
    else:
        if match_mode == "🎯 Title-Based Match":
            results = recommend_all_with_title_like(movie_input)
        else:
            results = fuzzy_find_and_display_all(movie_input)

        if results:
            for title, poster, overview, rating in results:
                with st.container():
                    cols = st.columns([1, 3])
                    with cols[0]:
                        st.image(poster, width=180)
                    with cols[1]:
                        st.subheader(title)
                        st.markdown(f"**Rating:** ⭐ {rating}")
                        st.write(overview)
        else:
            st.warning("No recommendations found.")
