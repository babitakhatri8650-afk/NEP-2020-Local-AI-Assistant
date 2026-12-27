
from pathlib import Path
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from functools import lru_cache
from src.document_loader import extract_text_from_pdf, create_chunks

# Project paths
ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "data" / "documents" / "NEP_2020.pdf"
OUTPUT_DIR = ROOT / "outputs"

INDEX_PATH = OUTPUT_DIR / "nep_index.faiss"
METADATA_PATH = OUTPUT_DIR / "nep_metadata.json"

# Load a lightweight embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def build_vector_database():

    print("Loading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    print("Extracting PDF text...")

    pages = extract_text_from_pdf(PDF_PATH)

    print("Creating text chunks...")

    chunks = create_chunks(pages)

    if not chunks:
        raise ValueError("No text chunks found in the PDF.")

    # Extract text from chunks
    texts = [chunk["text"] for chunk in chunks]

    print("Generating embeddings...")

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    # Convert embeddings to float32
    embeddings = np.asarray(embeddings, dtype="float32")

    # Create FAISS index
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    # Add embeddings to the index
    index.add(embeddings)

    # Save the FAISS index
    OUTPUT_DIR.mkdir(exist_ok=True)

    faiss.write_index(index, str(INDEX_PATH))

    # Save text and page information
    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=4)

    print("\nVector database created successfully!")
    print("Total vectors:", index.ntotal)
    print("Embedding dimensions:", dimension)

@lru_cache(maxsize=1)
def load_embedding_model():
    return SentenceTransformer(MODEL_NAME)


@lru_cache(maxsize=1)
def load_faiss_index():
    return faiss.read_index(str(INDEX_PATH))


@lru_cache(maxsize=1)
def load_metadata():
    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)
    
def search_document(question, top_k=2):

    model = SentenceTransformer(MODEL_NAME)

    # Load saved index and metadata
    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    # Convert question into an embedding
    question_vector = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    question_vector = np.asarray(
        question_vector, dtype="float32"
    )

    # Search for similar chunks
    scores, indices = index.search(question_vector, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "text": chunks[idx]["text"],
            "page_number": chunks[idx]["page_number"],
            "similarity_score": float(score)
        })

    return results


if __name__ == "__main__":

    build_vector_database()

    print("\nTesting document search...")

    question = "What is the vision of National Education Policy 2020?"

    results = search_document(question)

    for result in results:

        print("\nSource page:", result["page_number"])
        print("Similarity:", round(result["similarity_score"], 4))
        print("Text:", result["text"][:400])
