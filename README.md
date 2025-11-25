## 🎬 Movie Recommendation System  
An end-to-end content-based Movie Recommender that suggests **5 similar movies with posters** using TMDB data and a Streamlit interface.

---

### 🔍 Project Overview  
This project uses TMDB movie and credits datasets, merges them, preprocesses text features, and generates movie recommendations using CountVectorizer + cosine similarity.  
Movie posters are fetched dynamically from the TMDB API and displayed in the Streamlit UI.

---

### 🧠 What I Built  
- Loaded & merged **tmdb_5000_movies.csv** and **tmdb_5000_credits.csv**  
- Extracted key features (id, title, genres, overview, keywords, cast, crew)  
- Preprocessed text (cleaning, stemming, combining)
- Vectorized content using **CountVectorizer (5000 features)**  
- Generated similarity matrix with **cosine similarity**  
- Created a **recommend()** function to fetch top 5 similar movies  
- Fetched posters from the TMDB API  
- Built a **Streamlit interface** with movie selection + poster display  

---

### 🛠 Tech Stack  
- Python  
- Pandas, NumPy  
- Scikit-learn  
- NLTK  
- Streamlit  
- Requests (for TMDB API)

---

### 🎯 Output
A working movie recommender system that displays:
- 5 recommended movies 
- Movie posters