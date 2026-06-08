import pickle
import streamlit as st
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

CLIENT_ID = "YOUR_SPOTIFY_CLIENT_ID"
CLIENT_SECRET = "YOUR_SPOTIFY_CLIENT_SECRET"

client_credentials_manager = SpotifyClientCredentials(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET
)

sp = spotipy.Spotify(
    client_credentials_manager=client_credentials_manager
)

def get_song_album_cover_url(song_name, artist_name):
    try:
        search_query = f"track:{song_name} artist:{artist_name}"
        results = sp.search(q=search_query, type="track")

        if results["tracks"]["items"]:
            track = results["tracks"]["items"][0]
            return track["album"]["images"][0]["url"]

    except Exception:
        pass

    return "https://i.postimg.cc/0QNxYz4V/social.png"

music = pickle.load(open("df.pkl", "rb"))
model, vectors = pickle.load(open("model.pkl", "rb"))

def recommend(song):
    index = music[music["song"] == song].index[0]

    distances, indices = model.kneighbors(
        [vectors[index]],
        n_neighbors=6
    )

    recommended_music_names = []
    recommended_music_posters = []

    for i in indices[0][1:]:
        artist = music.iloc[i]["artist"]
        song_name = music.iloc[i]["song"]

        recommended_music_names.append(song_name)

        recommended_music_posters.append(
            get_song_album_cover_url(song_name, artist)
        )

    return recommended_music_names, recommended_music_posters

st.header("🎵 Music Recommender System")

music_list = music["song"].values

selected_song = st.selectbox(
    "Type or select a song from the dropdown",
    music_list
)

if st.button("Show Recommendation"):
    recommended_music_names, recommended_music_posters = recommend(
        selected_song
    )

    col1, col2, col3, col4, col5 = st.columns(5)

    cols = [col1, col2, col3, col4, col5]

    for i in range(5):
        with cols[i]:
            st.text(recommended_music_names[i])
            st.image(recommended_music_posters[i])