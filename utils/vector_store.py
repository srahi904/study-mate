import math
import re
from collections import Counter
import numpy as np

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "he",
    "in", "is", "it", "its", "of", "on", "that", "the", "to", "was", "were",
    "will", "with", "this", "these", "those", "or", "not", "can", "but", "if",
    "into", "about", "what", "which", "who", "how", "when", "where", "why",
    "your", "you", "we", "they", "their", "our", "all", "also", "have", "had",
    "explain", "tell", "give", "me", "please", "define", "describe", "pdf",
}


def tokenize(text: str) -> list[str]:
    """Tokenize text into lowercase alphanumeric terms excluding stopwords."""
    tokens = re.findall(r"[a-zA-Z0-9_]{2,}", text.lower())
    return [t for t in tokens if t not in STOPWORDS]


def chunk_pages(
    pages: list[dict],
    filename: str = "document.pdf",
    chunk_size: int = 450,
    overlap: int = 90,
) -> list[dict]:
    """Split extracted PDF pages into overlapping chunks with filename and page metadata."""
    chunks: list[dict] = []
    chunk_id = 0

    for page_data in pages:
        page_num = page_data["page"]
        text = re.sub(r"\s+", " ", page_data.get("text", "")).strip()
        if not text:
            continue

        # Infer a concise topic label from the first non-trivial words on the page
        topic_words = [w.title() for w in tokenize(text)[:3]]
        topic = " ".join(topic_words) if topic_words else f"Page {page_num}"

        start = 0
        while start < len(text):
            end = min(len(text), start + chunk_size)
            if end < len(text):
                space_pos = text.rfind(" ", start + chunk_size // 2, end)
                if space_pos > start:
                    end = space_pos

            chunk_text = text[start:end].strip()
            if len(chunk_text) >= 20:
                chunk_id += 1
                chunks.append(
                    {
                        "chunk_id": chunk_id,
                        "filename": filename,
                        "page": page_num,
                        "topic": topic,
                        "text": chunk_text,
                        "tokens": tokenize(chunk_text),
                    }
                )
            if end >= len(text):
                break
            start = max(start + 1, end - overlap)

    return chunks


class LocalVectorStore:
    """Lightweight in-memory TF-IDF vector index supporting multi-document retrieval."""

    def __init__(self, chunks: list[dict]):
        self.chunks = chunks
        self.vocab: dict[str, int] = {}
        self.idf: np.ndarray = np.zeros(0, dtype=np.float32)
        self.matrix: np.ndarray = np.zeros((0, 0), dtype=np.float32)
        self._build_index()

    def _build_index(self) -> None:
        docs = [c["tokens"] for c in self.chunks]
        n_docs = len(docs)
        if n_docs == 0:
            return

        df: Counter[str] = Counter()
        for tokens in docs:
            df.update(set(tokens))

        self.vocab = {term: idx for idx, term in enumerate(df.keys())}
        n_terms = len(self.vocab)
        if n_terms == 0:
            return

        self.idf = np.array(
            [math.log((n_docs + 1) / (df[term] + 1)) + 1.0 for term in self.vocab],
            dtype=np.float32,
        )
        mat = np.zeros((n_docs, n_terms), dtype=np.float32)

        for row_idx, tokens in enumerate(docs):
            counts = Counter(tokens)
            total = max(1, len(tokens))
            for term, cnt in counts.items():
                col_idx = self.vocab[term]
                mat[row_idx, col_idx] = (cnt / total) * self.idf[col_idx]

        norms = np.linalg.norm(mat, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        self.matrix = mat / norms

    def search(self, query: str, top_k: int = 5, min_score: float = 0.06) -> list[dict]:
        """Return top-k matching chunks with similarity scores."""
        if self.matrix.size == 0:
            return []

        q_tokens = tokenize(query)
        if not q_tokens:
            return []

        q_vec = np.zeros(len(self.vocab), dtype=np.float32)
        q_counts = Counter(q_tokens)
        for term, cnt in q_counts.items():
            if term in self.vocab:
                idx = self.vocab[term]
                q_vec[idx] = (cnt / len(q_tokens)) * self.idf[idx]

        q_norm = np.linalg.norm(q_vec)
        if q_norm == 0:
            return []
        q_vec = q_vec / q_norm

        scores = self.matrix @ q_vec
        phrase = " ".join(q_tokens)
        for i, chunk in enumerate(self.chunks):
            low = chunk["text"].lower()
            if len(q_tokens) >= 2 and phrase in low:
                scores[i] += 0.3

        ranked = np.argsort(scores)[::-1]
        results: list[dict] = []
        for idx in ranked:
            score = float(scores[int(idx)])
            if score < min_score:
                break
            results.append({**self.chunks[int(idx)], "score": score})
            if len(results) >= top_k:
                break

        return results
