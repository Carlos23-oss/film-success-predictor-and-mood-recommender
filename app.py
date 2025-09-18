from flask import Flask, request, render_template
import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import os

app = Flask(__name__)

ARTIFACTS_PATH = "recommender_artifacts"
df = pd.read_parquet(os.path.join(ARTIFACTS_PATH, "df_rec.parquet"))
embeddings = np.load(os.path.join(ARTIFACTS_PATH, "embeddings.npy")).astype("float32")
index = faiss.read_index(os.path.join(ARTIFACTS_PATH, "faiss.index"))

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
model.max_seq_length = 128

@app.route("/")
def form():
    return render_template("form.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    query = request.form.get("query")
    if not query:
        return "Debes escribir una descripción.", 400
    query_emb = model.encode([query], convert_to_numpy=True, normalize_embeddings=True).astype("float32")
    _, idxs = index.search(query_emb, 5)
    recs = df.iloc[idxs[0]][["tmdb_original_title", "combined_genres"]]
    return "<h2>Recomendaciones:</h2>" + recs.to_html(index=False)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)