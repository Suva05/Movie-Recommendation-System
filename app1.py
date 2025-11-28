import streamlit as st
import pandas as pd
import numpy as np
import requests

def fetch_poster(movie_id):
    response = requests.get(f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=5456102c07f5256ee468430b9da5d692")
    data = response.json()
    if data.get("status_code"):
        return "https://via.placeholder.com/500x750?text=No+Image"
    if "poster_path" in data and data["poster_path"]:
        return "https://image.tmdb.org/t/p/original/" + data['poster_path']
    else:
        return "https://via.placeholder.com/500x750?text=No+Image"

def reccomend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies = []
    recommended_movies_poster = []
    for i in movies_list:
        if 'id' in movies.columns:
            movie_id = movies.iloc[i[0]]['id']
        else:
            movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_poster.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_poster

st.title("movie_recommendation_system")
import pickle
movies_dict = pickle.load(open("movie_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open("similarity.pkl", "rb"))
selected_movie_name = st.selectbox(
    'How would you like to be contacted?',
    movies['title'].values
)
if st.button('Recommend'):
    names, posters = reccomend(selected_movie_name)
    col1, col2, col3 = st.columns(3)

    with col1:
        st.header(names[0])
        st.image(posters[0])

    with col2:
        st.header(names[1])
        st.image(posters[1])

    with col3:
        st.header(names[2])
        st.image(posters[2])
