from __future__ import annotations

from pathlib import Path
import numpy as np


class EmbeddingLoader:

    _instance = None

    def __new__(
        cls,
        embedding_file: str | None = None,
    ):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._loaded = False
        return cls._instance

    def __init__(
        self,
        embedding_file: str | None = None,
    ):
        if self._loaded:
            return

        if embedding_file is None:
            project_root = Path(__file__).resolve().parents[2]
            embedding_file = (
                project_root
                / "outputs"
                / "embeddings"
                / "candidate_embeddings.npz"
            )

        self.embedding_file = Path(embedding_file)

        if not self.embedding_file.exists():
            raise FileNotFoundError(
                f"Embedding cache not found: {self.embedding_file}"
            )

        data = np.load(
            self.embedding_file,
            allow_pickle=True,
        )

        self.candidate_ids = data["candidate_ids"]
        self.candidate_embeddings = data["candidate_embeddings"]
        self.headline_embeddings = data["headline_embeddings"]
        self.summary_embeddings = data["summary_embeddings"]
        self.skills_embeddings = data["skills_embeddings"]
        self.job_embedding = data["job_embedding"]

        self.id_to_index = {
            candidate_id: index
            for index, candidate_id in enumerate(self.candidate_ids)
        }

        self._loaded = True

    def has_candidate(self, candidate_id: str) -> bool:
        return candidate_id in self.id_to_index

    def get_index(self, candidate_id: str) -> int:
        try:
            return self.id_to_index[candidate_id]
        except KeyError:
            raise KeyError(f"Candidate '{candidate_id}' not found.")

    def get_embedding(
        self,
        embeddings: np.ndarray,
        candidate_id: str,
    ) -> np.ndarray:
        return embeddings[self.get_index(candidate_id)]

    def get_candidate_embedding(self, candidate_id: str) -> np.ndarray:
        return self.get_embedding(
            self.candidate_embeddings,
            candidate_id,
        )

    def get_headline_embedding(self, candidate_id: str) -> np.ndarray:
        return self.get_embedding(
            self.headline_embeddings,
            candidate_id,
        )

    def get_summary_embedding(self, candidate_id: str) -> np.ndarray:
        return self.get_embedding(
            self.summary_embeddings,
            candidate_id,
        )

    def get_skills_embedding(self, candidate_id: str) -> np.ndarray:
        return self.get_embedding(
            self.skills_embeddings,
            candidate_id,
        )

    def get_job_embedding(self) -> np.ndarray:
        return self.job_embedding

    def total_candidates(self) -> int:
        return len(self.candidate_ids)