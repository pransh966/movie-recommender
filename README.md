# Movie Recommendation System

This project is a movie recommendation app that suggests films similar to the one you select.

It uses **machine learning and deep learning techniques** to create numerical representations of each movie, called **embeddings**, which capture the content and characteristics of a movie.

To quickly find similar movies, the system uses **FAISS**, a library optimized for fast similarity search on large datasets.

The app provides an easy-to-use interface, allowing users to discover new movies efficiently.

You can try the live demo here:  
https://movie-recommender-c8ejydn9m4lct7xg4m4tn3.streamlit.app/

---

## Features

- Suggests movies based on the one you choose.  
- Uses **embeddings** to understand movie similarities.  
- Fast search and recommendations using **FAISS**.  
- Simple and interactive interface for easy use.  

---

## How It Works

1. Movie data is collected and organized into a dataset.  
2. Each movie is converted into an **embedding** that represents its features.  
3. **FAISS** is used to search these embeddings quickly to find similar movies.  
4. When a user selects a movie, the system shows a list of recommendations based on similarity.  

---

## Tech Stack

- **Python** – main programming language used for development  
- **Pandas** – for data manipulation and preprocessing  
- **NumPy** – for numerical operations and handling arrays  
- **Scikit-learn** – for machine learning preprocessing and model utilities  
- **FAISS** – for fast similarity search and nearest neighbor retrieval  
- **Pickle** – for saving and loading processed data and models  
- **NumPy `.npy` files** – for storing movie embeddings  
- **Streamlit** – for building an interactive user interface  
- **Deep Learning Models / Embeddings** – to generate vector representations of movies  
- **Git & GitHub** – version control and code repository  
- **Streamlit Cloud** – for deployment and hosting the web app  

---

## Future Improvements

- Add movie posters and summaries for a better user experience.  
- Implement a user login system to save preferences.  
- Combine content‑based recommendations with user ratings for personalization.  
- Optimize embeddings using deep learning for more accurate recommendations.  

---

## Author

**Pranshul Khokhar**  
B.Tech AIML Student  
Machine Learning and SWE Enthusiast
