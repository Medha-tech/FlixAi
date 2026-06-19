# 🎬 FlixAi – AI-Powered Movie Recommendation System

> AI-powered movie recommendation system using NLP, Streamlit, and TMDB API.

## 📌 Overview

FlixAi is a content-based movie recommendation system that suggests movies similar to a selected movie using Natural Language Processing (NLP) techniques. The system analyzes movie metadata such as genres, cast, crew, keywords, tagline, and overview to identify similar movies and generate recommendations.

The application is built using Python and Streamlit, while movie posters, ratings, and additional information are fetched dynamically using the TMDB API.

---

## 🚀 Features

- 🎥 Content-Based Movie Recommendations
- 🧠 NLP-Powered Similarity Engine
- 🔍 Fuzzy Movie Title Matching
- 🖼️ Real-Time Movie Posters via TMDB API
- ⭐ Movie Ratings and Overview Display
- 🚀 Interactive Streamlit Web Interface
- ⚡ Fast Recommendations using Precomputed Similarity Matrix

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Libraries
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Requests
- Pickle
- AST
- Difflib

### API
- TMDB (The Movie Database) API

---

## 📊 Dataset

The project uses the following datasets obtained from Kaggle:

### Movies Dataset
Contains:
- Movie ID
- Title
- Genres
- Keywords
- Tagline
- Overview
- Popularity

### Credits Dataset
Contains:
- Movie ID
- Title
- Cast
- Crew

Both datasets are merged using the movie title and then processed for feature extraction.

---

## 🧠 NLP Methodology

FlixAi uses the **Bag-of-Words (BoW)** approach through Scikit-learn's `CountVectorizer`.

### Workflow

1. Extract movie metadata:
   - Genres
   - Keywords
   - Cast
   - Crew
   - Tagline
   - Overview

2. Combine all features into a single text column.

3. Convert text into numerical vectors using:
   ```python
   CountVectorizer()
   ```

4. Calculate similarity between movies using:
   ```python
   cosine_similarity()
   ```

5. Recommend the Top 5 most similar movies.

---

## 🏗️ Project Architecture

```text
TMDB & Kaggle Dataset
          │
          ▼
Data Cleaning & Feature Engineering
          │
          ▼
Combined Features Creation
          │
          ▼
CountVectorizer (Bag of Words)
          │
          ▼
Cosine Similarity Matrix
          │
          ▼
movies.pkl + similarity.pkl
          │
          ▼
Streamlit Web Application
          │
          ▼
Movie Recommendations + Posters
```

---

## 📂 Project Structure

```text
FlixAi/
│
├── data/
│   ├── movies.pkl
│   └── similarity.pkl
│
├── movies.ipynb
├── web_app.py
├── requirements.txt
├── README.md
│
└── datasets/
    ├── tmdb_5000_movies.csv
    └── tmdb_5000_credits.csv
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/Medha-tech/FlixAi.git
cd FlixAi
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run web_app.py
```

---

## 🚧 Challenges Faced

### Recommendation Accuracy
Initially, recommendations were not consistently returning the most relevant movies.

**Solution**
- Corrected similarity ranking logic.
- Fixed DataFrame indexing issues.
- Improved recommendation selection process.

### User Input Errors
Users may enter incomplete or misspelled movie titles.

**Solution**
- Implemented fuzzy matching using `difflib.get_close_matches()`.

### Missing Posters
Some movies returned invalid poster paths from TMDB.

**Solution**
- Added fallback handling for unavailable posters.

---

## 🔮 Future Enhancements

- TF-IDF Based Recommendations
- Word2Vec Embeddings
- BERT-Based Semantic Recommendations
- Collaborative Filtering
- Genre-Based Filtering
- User Authentication
- Watchlist Functionality
- Cloud Deployment

---

## 📈 CRISP-DM Methodology

This project follows the CRISP-DM framework:

1. Business Understanding
2. Data Understanding
3. Data Preparation
4. Feature Engineering
5. Model Development
6. Model Evaluation
7. Model Refinement
8. Deployment

---

## 👩‍💻 Author

**Medha Ramanathan**

Aspiring AI/ML Engineer passionate about Machine Learning, NLP, and Generative AI.

GitHub: **@Medha-tech**

---
