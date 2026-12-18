
import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class FinancialRAGPipeline:

    def __init__(
        self,
        model_name="all-MiniLM-L6-v2",
        chunk_size=1000,
        chunk_overlap=200
    ):
        self.model = SentenceTransformer(model_name)
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.index = None
        self.chunks = []

    def create_chunks(self, extracted_pages):
        """Split extracted PDF text into overlapping chunks."""

        self.chunks = []

        for page in extracted_pages:

            text = page["text"]

            if not text:
                continue

            start = 0

            while start < len(text):

                end = start + self.chunk_size
                chunk_text = text[start:end].strip()

                if chunk_text:
                    self.chunks.append({
                        "text": chunk_text,
                        "source": page["source"],
                        "page": page["page"]
                    })

                start += self.chunk_size - self.chunk_overlap

        return self.chunks

    def build_vector_index(self):
        """Create embeddings and build a FAISS index."""

        if not self.chunks:
            raise ValueError("No chunks available. Create chunks first.")

        texts = [chunk["text"] for chunk in self.chunks]

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=True
        )

        embeddings = np.asarray(embeddings, dtype="float32")

        faiss.normalize_L2(embeddings)

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)

        return self.index

    def retrieve(self, question, top_k=5):
        """Retrieve the most relevant document chunks."""

        if self.index is None:
            raise ValueError("Build the vector index before retrieval.")

        question_embedding = self.model.encode(
            [question],
            convert_to_numpy=True
        ).astype("float32")

        faiss.normalize_L2(question_embedding)

        scores, indices = self.index.search(
            question_embedding,
            min(top_k, len(self.chunks))
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index == -1:
                continue

            result = self.chunks[index].copy()
            result["similarity_score"] = float(score)

            results.append(result)

        return results

    def save_index(self, directory="vector_store"):
        """Save FAISS index and document chunks."""

        if self.index is None:
            raise ValueError("No vector index available to save.")

        os.makedirs(directory, exist_ok=True)

        faiss.write_index(
            self.index,
            os.path.join(directory, "financial_index.faiss")
        )

        with open(
            os.path.join(directory, "financial_chunks.pkl"),
            "wb"
        ) as file:
            pickle.dump(self.chunks, file)

        print(f"Vector index saved in: {directory}")

    def load_index(self, directory="vector_store"):
        """Load saved FAISS index and document chunks."""

        index_path = os.path.join(
            directory,
            "financial_index.faiss"
        )

        chunks_path = os.path.join(
            directory,
            "financial_chunks.pkl"
        )

        self.index = faiss.read_index(index_path)

        with open(chunks_path, "rb") as file:
            self.chunks = pickle.load(file)

        print(f"Vector index loaded from: {directory}")
