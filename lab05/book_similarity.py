"""Calculeaza similaritatea cartilor din datasetul laboratoarelor 2 si 3."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


LAB_DIR = Path(__file__).resolve().parent
DATASET_PATH = LAB_DIR / "books.csv"
MATRIX_PATH = LAB_DIR / "cosine_similarity_matrix.npz"
INDEX_PATH = LAB_DIR / "book_index.csv"
def clean_description(value: object) -> str:
    """Normalizeaza descrierea text simplu: litere mici si spatii uniforme."""
    if pd.isna(value):
        return ""
    return " ".join(str(value).split()).lower()


def main() -> None:
    books = pd.read_csv(DATASET_PATH)
    required = {"isbn13", "title", "authors", "categories", "description"}
    missing = required.difference(books.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")

    books["clean_description"] = books["description"].map(clean_description)
    books = books.loc[books["clean_description"].str.len() > 0].reset_index(drop=True)
    if books.empty:
        raise ValueError("No non-empty book descriptions found.")

    vectorizer = TfidfVectorizer(stop_words="english", dtype=np.float32)
    tfidf = vectorizer.fit_transform(books["clean_description"])
    similarities = cosine_similarity(tfidf, dense_output=True).astype(np.float32, copy=False)
    np.savez_compressed(MATRIX_PATH, similarities=similarities)

    index = books[["isbn13", "title", "authors", "categories"]].copy()
    index.insert(0, "matrix_index", np.arange(len(index), dtype=np.int32))
    index.to_csv(INDEX_PATH, index=False)

    print(f"Carti cu descriere: {len(books)} / {len(pd.read_csv(DATASET_PATH))}")
    print(f"Numar de termeni TF-IDF: {tfidf.shape[1]}")
    print(f"Dimensiunea matricei: {similarities.shape}")
    print(f"Matrice salvata in: {MATRIX_PATH.name}")
    print(f"Index salvat in: {INDEX_PATH.name}")
    print("Similaritatile dintre perechi sunt in matricea salvata.")


if __name__ == "__main__":
    main()
