from __future__ import annotations

from typing import Dict

import numpy as np

from src.embeddings.embedding_loader import EmbeddingLoader
from src.preprocessing.candidate import Candidate


class SemanticFeatures:

    def __init__(self):
        self.loader = EmbeddingLoader()

    @staticmethod
    def _cosine_similarity(
        embedding1: np.ndarray,
        embedding2: np.ndarray,
    ) -> float:
        return float(np.dot(embedding1, embedding2))

    def generate(
        self,
        candidate: Candidate,
        job=None,
    ) -> Dict[str, float]:

        if not self.loader.has_candidate(candidate.candidate_id):
            return {
                "semantic_similarity": 0.0,
                "headline_similarity": 0.0,
                "summary_similarity": 0.0,
                "skills_similarity": 0.0,
                "semantic_score": 0.0,
            }

        job_embedding = self.loader.get_job_embedding()

        profile_embedding = self.loader.get_candidate_embedding(
            candidate.candidate_id
        )

        headline_embedding = self.loader.get_headline_embedding(
            candidate.candidate_id
        )

        summary_embedding = self.loader.get_summary_embedding(
            candidate.candidate_id
        )

        skills_embedding = self.loader.get_skills_embedding(
            candidate.candidate_id
        )

        semantic_similarity = self._cosine_similarity(
            profile_embedding,
            job_embedding,
        )

        headline_similarity = self._cosine_similarity(
            headline_embedding,
            job_embedding,
        )

        summary_similarity = self._cosine_similarity(
            summary_embedding,
            job_embedding,
        )

        skills_similarity = self._cosine_similarity(
            skills_embedding,
            job_embedding,
        )

        semantic_score = (
            semantic_similarity * 0.40
            + headline_similarity * 0.20
            + summary_similarity * 0.20
            + skills_similarity * 0.20
        )

        return {
            "semantic_similarity": round(semantic_similarity, 6),
            "headline_similarity": round(headline_similarity, 6),
            "summary_similarity": round(summary_similarity, 6),
            "skills_similarity": round(skills_similarity, 6),
            "semantic_score": round(semantic_score, 6),
        }