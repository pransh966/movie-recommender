 Movie Recommendation System

A content-based movie recommendation engine built over a dataset of 50,000+ movies, using sentence embeddings and FAISS for fast nearest-neighbor retrieval. Deployed as an interactive Streamlit web app.

🔗 Live Demo


How It Works

Each movie is converted into a dense vector embedding that captures its genre, plot, cast, and metadata. When you select a movie, FAISS searches the embedding space to return the most similar titles — in milliseconds, even across 50K+ entries.


Movie data is loaded and preprocessed (handling nulls, normalizing text fields).
A sentence embedding model generates a fixed-size vector per movie from combined text features.
Embeddings are indexed with FAISS for efficient approximate nearest-neighbor search.
At query time, the input movie's embedding is used to retrieve the top-N closest matches.



Features


Recommendations based on semantic similarity, not just genre tags
Sub-second search across 50,000+ movies using FAISS indexing
Modular preprocessing pipeline — easy to swap datasets or embedding models
Interactive UI built with Streamlit



Tech Stack

LayerTechnologyLanguagePythonEmbeddingsSentence Transformers (all-MiniLM-L6-v2)Similarity SearchFAISSData ProcessingPandas · NumPyUIStreamlitDeploymentStreamlit Cloud


Project Structure

movie-recommender/
├── app.py                  # Streamlit UI and recommendation logic
├── movie_embeddings.npy    # Precomputed movie embeddings
├── movie_faiss.index       # FAISS index file
├── movies_df.pkl           # Processed movie dataframe
├── title.pkl               # Movie title lookup
├── requirements.txt
└── README.md


Getting Started

bashgit clone https://github.com/pransh966/movie-recommender.git
cd movie-recommender
pip install -r requirements.txt
streamlit run app.py


Future Improvements


Add movie posters via TMDB API
Hybrid recommendations combining content similarity + user ratings
User login to save watch history and preferences
Re-rank results using a lightweight neural reranker


