from __future__ import annotations

from typing import List

import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    _model = None

    def __init__(
        self,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
    ):

        if EmbeddingModel._model is None:
            EmbeddingModel._model = SentenceTransformer(model_name)

        self.model = EmbeddingModel._model

    def encode(
        self,
        text: str,
    ) -> np.ndarray:

        embedding = self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False,
        )

        return embedding.astype(np.float32)

    def encode_batch(
        self,
        texts: List[str],
        batch_size: int = 64,
        show_progress_bar: bool = True,
    ) -> np.ndarray:

        if len(texts) == 0:
            return np.empty((0, 384), dtype=np.float32)

        embeddings = self.model.encode(
            texts,
            batch_size=batch_size,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=show_progress_bar,
        )

        return embeddings.astype(np.float32)

    def encode_candidate(
        self,
        candidate_text: str,
    ) -> np.ndarray:

        return self.encode(candidate_text)

    def encode_candidates(
        self,
        candidate_texts: List[str],
        batch_size: int = 64,
    ) -> np.ndarray:

        return self.encode_batch(
            candidate_texts,
            batch_size=batch_size,
        )

    def encode_job(
        self,
        job_text: str,
    ) -> np.ndarray:

        return self.encode(job_text)

    @staticmethod
    def cosine_similarity(
        embedding1: np.ndarray,
        embedding2: np.ndarray,
    ) -> float:

        return float(np.dot(embedding1, embedding2))

    @staticmethod
    def pairwise_similarity(
        candidate_embeddings: np.ndarray,
        job_embedding: np.ndarray,
    ) -> np.ndarray:

        return np.dot(candidate_embeddings, job_embedding)