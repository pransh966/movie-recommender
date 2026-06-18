# Movie Recommendation System

A content-based movie recommendation system built using Python and FAISS for efficient similarity search. The application recommends movies based on semantic similarity and provides an interactive user interface using Streamlit.

## Overview

This project leverages embedding-based similarity search to generate personalized movie recommendations from a dataset of over 50,000 movies. FAISS is used for fast nearest-neighbor retrieval, enabling real-time recommendations.

## Features

* Content-based movie recommendation
* Similarity search using FAISS
* Real-time recommendations
* Interactive Streamlit interface
* Efficient retrieval over 50,000+ movies
* Modular preprocessing pipeline

## Tech Stack

* Python
* Pandas
* NumPy
* Scikit-Learn
* FAISS
* Streamlit

## Project Structure

```text
movie-recommendation-system/
│
├── app.py
├── movie_embeddings.npy
├── movie_faiss.index
├── movies_df.pkl
├── requirements.txt
├── README.md
└── assets/
```

## Dataset

The recommendation engine is built on a movie dataset containing more than 50,000 movies. Metadata and text features are processed to generate vector embeddings used for similarity search.

## Methodology

1. Data preprocessing and feature engineering.
2. Generation of movie embeddings.
3. Construction of a FAISS index for efficient nearest-neighbor retrieval.
4. Recommendation generation based on embedding similarity.
5. Interactive visualization through Streamlit.

## Installation

Clone the repository:

```bash
git clone https://github.com/pransh966/movie-recommendation-system.git
cd movie-recommendation-system
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Future Improvements

* Hybrid recommendation system
* User-based collaborative filtering
* Deep learning-based embeddings
* Movie poster integration using TMDB API
* User ratings and watchlist functionality
* Docker deployment

## Author

Pranshul Khokhar

GitHub: https://github.com/pransh966
