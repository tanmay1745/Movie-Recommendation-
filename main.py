import streamlit as st
import pickle
import pandas as pd
import requests


st.title("Movie Recommendation System")

movies_dict = pickle.load(open("movies.pkl", "rb"))
movies = pd.DataFrame(movies_dict) 

similarity = pickle.load(open("similarity.pkl", "rb"))

def fetch_poster(movie_id):
    response = requests.get("https://api.themoviedb.org/3/movie/{}?api_key=185dc0c4e24b485c37c6ac6f90b7bffd&langauge=en-US".format(movie_id))
    data = response.json()
    return "https://image.tmdb.org/t/p/original/" + data["poster_path"]


def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    s = similarity[movie_index]
    r_list = sorted(list(enumerate(s)),reverse=True, key=lambda x:x[1])[1:6]
    
    recommended_list = []
    recommended_poster = []
    for i in r_list:
        movie_id = movies.iloc[i[0]].id
        
        recommended_list.append(movies.iloc[i[0]].title)
        # fetch poster
        recommended_poster.append(fetch_poster(movie_id))

    return recommended_list, recommended_poster

selected_movie = st.selectbox("Select Movie:",movies["title"].values)

if st.button("Recommend"):
    name, poster = recommend(selected_movie)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(name[0])
        st.image(poster[0])
    with col2:
        st.text(name[1])
        st.image(poster[1])
    with col3:
        st.text(name[2])
        st.image(poster[2])
    with col4:
        st.text(name[3])
        st.image(poster[3])
    with col5:
        st.text(name[4])
        st.image(poster[4])


