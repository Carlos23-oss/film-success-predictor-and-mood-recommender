# film-success-predictor-and-mood-recommender
Dual machine learning apps for the film industry: (1) a predictive model that forecasts the economic success and audience acceptance of audiovisual content, and (2) a mood-based movie recommender that personalizes suggestions using user emotion and genre preferences. Built with Python and Streamlit.

1) Movie Recommender — README (Portfolio-ready)
# Movie Recommender 🎬

A **content-based movie recommender** that suggests films similar to a user’s favorites using text features (e.g., genres, keywords, overview) and vector similarity.

**Author:** Carlos Onrubia Rodríguez — *Data Scientist & Analytics*

---

## ✨ Features
- Content-based recommendations using TF-IDF / CountVectorizer + cosine similarity.
- Fast retrieval via precomputed similarity matrix.
- Clean separation of concerns: data processing, modeling, and serving (Streamlit / CLI).
- Docker support for easy local deployment.

---

## 🧰 Tech Stack
- **Python 3.11**
- **pandas**, **numpy**, **scikit-learn**
- **Streamlit** (UI)
- **Docker** (optional)

---

## 📂 Project Structure


.
├─ app/
│ ├─ app.py # Streamlit UI (search + recommends top-N)
│ ├─ recommender.py # Feature extraction + similarity + top-N
│ └─ utils.py # Helpers (cleaning, caching, formatting)
├─ data/
│ ├─ movies.csv # Titles, genres, overview, keywords, etc.
│ └─ links.md # (Optional) Sources / notes
├─ requirements.txt
├─ Dockerfile
└─ README.md


---

## 🧠 How It Works
1. **Preprocess** text fields (lowercase, punctuation removal, optional lemmatization).
2. **Vectorize** with TF-IDF or CountVectorizer on concatenated features (e.g., genres + keywords + overview).
3. **Compute similarity** (cosine) and cache the matrix.
4. On query (movie title), return **Top-N most similar** titles with scores.

---

## 🚀 Run Locally
```bash
# 1) Create & activate virtual env (Windows PowerShell)
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1

# 2) Install
pip install -r requirements.txt

# 3) Start Streamlit app
streamlit run app/app.py


Open: http://localhost:8501

CLI option (if provided):
python -m app.recommender --title "The Matrix" --topn 10

🐳 Run with Docker (optional)
docker build -t movie-recommender .
docker run --rm -p 8501:8501 movie-recommender

📊 Example Outputs

Top-N list with similarity scores

Optional poster thumbnails (if IDs/URLs provided)

Explanations: top contributing keywords (if enabled)

🔍 Notes on Data

Expected columns: movie_id, title, genres, overview, keywords (adjust in recommender.py).

Replace data/movies.csv with your dataset or point to a public source in links.md.

🧑‍💻 Author

Carlos Onrubia Rodríguez
Data Scientist & Analytics
[Add email / LinkedIn]


---

# 2) Movie Success Predictor — README (Portfolio-ready)

```markdown
# Movie Success Predictor 📈

A **predictive model** that estimates a movie’s likelihood of success (e.g., box office revenue category or rating bucket) from metadata such as budget, cast size, genres, and text signals.

**Author:** Carlos Onrubia Rodríguez — *Data Scientist & Analytics*

---

## 🎯 Problem Definition
Predict a **success target** for a movie (classification or regression).  
Examples:
- **Classification:** Hit vs. Non-hit, or multi-class revenue tiers.
- **Regression:** Log-revenue or average rating.

*(Adjust the target in `modeling/train.py` and config.)*

---

## ✨ Features
- End-to-end pipeline: data cleaning → feature engineering → training → evaluation.
- Mixed features: numeric (budget), categorical (genres), and text (overview/keywords).
- Model options: Logistic Regression / Random Forest / Gradient Boosting (configurable).
- Exported artifacts: trained model + preprocessors (joblib).
- Inference app with **Streamlit** and optional **CLI/Batch** mode.
- Docker support for reproducibility.

---

## 🧰 Tech Stack
- **Python 3.11**
- **pandas**, **numpy**
- **scikit-learn**
- **Streamlit**
- **joblib**
- **Docker** (optional)

---

## 📂 Project Structure


.
├─ app/
│ ├─ app.py # Streamlit UI for interactive inference
│ └─ inference.py # Loads model + preprocessor, runs predict()
├─ modeling/
│ ├─ train.py # Train pipeline + evaluation + save artifacts
│ ├─ features.py # Feature engineering (numeric/categorical/text)
│ └─ config.yaml # Target, model type, params, columns
├─ artifacts/
│ ├─ model.joblib # Saved estimator
│ └─ preprocessor.joblib # Encoders, scalers, vectorizers
├─ data/
│ ├─ movies_train.csv
│ └─ movies_test.csv
├─ requirements.txt
├─ Dockerfile
└─ README.md


---

## 🧠 How It Works
1. **Feature Engineering** (`modeling/features.py`)
   - Numeric (e.g., budget, runtime) → impute + scale
   - Categorical (e.g., genres) → one-hot or multi-label binarization
   - Text (overview/keywords) → TF-IDF (optional)
2. **Modeling** (`modeling/train.py`)
   - Split train/valid (or cross-validation)
   - Train model (e.g., Logistic Regression or Gradient Boosting)
   - Evaluate (AUC / F1 / RMSE depending on task)
   - Save `artifacts/model.joblib` and `preprocessor.joblib`
3. **Inference** (`app/inference.py`)
   - Load artifacts → transform inputs → predict
   - Streamlit UI for interactive predictions

---

## 🚀 Train & Evaluate (Local)
```bash
# 1) Create & activate virtual env (Windows PowerShell)
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1

# 2) Install
pip install -r requirements.txt

# 3) Train (adjust paths/params in modeling/config.yaml)
python modeling/train.py


Artifacts are saved under artifacts/.

▶️ Run the Inference App (Local)
streamlit run app/app.py


Open: http://localhost:8501

CLI option (if provided):
python -m app.inference --budget 30000000 --genres "Action,Sci-Fi" --runtime 120 ...

🐳 Run with Docker (optional)
# Build
docker build -t movie-success-predictor .

# Run Streamlit for inference
docker run --rm -p 8501:8501 movie-success-predictor

📊 Metrics & Reporting

Classification: Accuracy, Precision, Recall, F1, ROC-AUC.

Regression: RMSE, MAE, R².

Include a short Model Card if sharing results (data coverage, limitations, fairness).

🔍 Notes on Data

Provide data/movies_train.csv (and optional movies_test.csv) with required columns (budget, genres, cast size, overview…).

Update modeling/config.yaml to match your columns and target.

🧑‍💻 Author

Carlos Onrubia Rodríguez
Data Scientist & Analytic


---

If you want, I can also generate minimal **`requirements.txt`** and **`Dockerfile`** templates for each project (Streamlit UI + optional CLI) so your repos are turnkey for recruiters.
::contentReference[oaicite:0]{index=0}
