import streamlit as st
import pickle
import numpy as np
import faiss
import requests


st.set_page_config(page_title="Movie Recommender", layout="wide")

st.title("Movie Recommender 🎬")


TMDB_API_KEY = "b0b0271cd460b68ae03e438febb1e938"


@st.cache_resource
def load_data():
    movies = pickle.load(open("movies_df.pkl", "rb"))
    title_map = pickle.load(open("title.pkl", "rb"))
    embeddings = np.load("movie_embeddings.npy")
    index = faiss.read_index("movie_faiss.index")
    return movies, title_map, embeddings, index


movies_df, title_map, movie_vectors, faiss_index = load_data()


title_map_lower = {title.lower().strip(): idx for title, idx in title_map.items()}


def recommend(movie_name, top_k=5):
    movie_name = movie_name.lower().strip()

    if movie_name not in title_map_lower:
        return None

    idx = title_map_lower[movie_name]
    query_vec = movie_vectors[idx].reshape(1, -1)

    distances, indices = faiss_index.search(query_vec, 50)

    base_genres = set(movies_df.iloc[idx]["genres"])
    similar = []

    for movie_id, score in zip(indices[0], distances[0]):
        if movie_id == idx:
            continue

        genres = set(movies_df.iloc[movie_id]["genres"])

        if base_genres.intersection(genres):
            similar.append((movie_id, score))

    similar = sorted(similar, key=lambda x: x[1], reverse=True)[:top_k]

    if not similar:
        return None

    return movies_df.iloc[[i for i, _ in similar]]


@st.cache_data(ttl=86400)
def get_movie_details(title):
    url = "https://api.themoviedb.org/3/search/movie"
    params = {
        "api_key": TMDB_API_KEY,
        "query": title,
        "language": "en-US",
        "page": 1
    }

    try:
        r = requests.get(url, params=params, timeout=6)
        r.raise_for_status()
        data = r.json()

        if not data["results"]:
            return None, None, None

        movie = data["results"][0]
        poster_path = movie.get("poster_path")
        rating = movie.get("vote_average")
        overview = movie.get("overview", "No description available.")

        poster_url = f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else None

        return poster_url, rating, overview

    except:
        return None, None, None



all_titles = sorted(movies_df["title"].tolist())

selected_movie = st.selectbox(
    "Select a movie",
    options=all_titles,
    index=None,
    placeholder="Choose a movie...",
    help="Start typing to search"
)

if selected_movie:
    st.subheader(f"Similar to: {selected_movie}")

    with st.spinner("Loading..."):
        result_df = recommend(selected_movie)

    if result_df is None or result_df.empty:
        st.warning("No similar movies found.")
    else:
        cols = st.columns(5)

        for i, row in enumerate(result_df.itertuples()):
            poster_url, rating, description = get_movie_details(row.title)

            with cols[i % 5]:
                st.markdown('<div style="background-color: #f9f9f9; border-radius: 10px; padding: 10px; border: 1px solid #ddd; margin-bottom: 15px;">', unsafe_allow_html=True)

                if poster_url:
                    st.image(poster_url)
                else:
                    st.image("https://via.placeholder.com/300x450?text=No+Poster")

                st.markdown(f"**{row.title}**")

                if rating and rating > 0:
                    st.caption(f"Rating: {rating:.1f}")
                else:
                    st.caption("No rating")

                with st.expander("Description"):
                    st.write(description)

                st.markdown('</div>', unsafe_allow_html=True)

else:
    st.info("Select a movie to see recommendations.")


st.markdown("---")
st.caption("Built with Streamlit • Data from TMDB")
