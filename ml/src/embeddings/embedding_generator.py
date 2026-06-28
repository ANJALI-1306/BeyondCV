from __future__ import annotations

from pathlib import Path

import numpy as np
from tqdm import tqdm

from src.embeddings.embedding_model import EmbeddingModel
from src.embeddings.text_builder import TextBuilder
from src.preprocessing.candidate_parser import CandidateParser
from src.preprocessing.job_parser import JobParser
from src.preprocessing.loader import DataLoader


class EmbeddingGenerator:

    def __init__(
        self,
        output_dir: str = "outputs/embeddings",
        batch_size: int = 64,
    ):

        self.batch_size = batch_size

        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.loader = DataLoader()
        self.candidate_parser = CandidateParser()
        self.job_parser = JobParser()
        self.embedding_model = EmbeddingModel()

    def _encode_batch(
        self,
        candidate_ids,
        profile_texts,
        headline_texts,
        summary_texts,
        skills_texts,
        profile_embeddings,
        headline_embeddings,
        summary_embeddings,
        skills_embeddings,
        ids,
    ):

        if not profile_texts:
            return

        profile_embeddings.append(
            self.embedding_model.encode_candidates(
                profile_texts,
                batch_size=self.batch_size,
            )
        )

        headline_embeddings.append(
            self.embedding_model.encode_candidates(
                headline_texts,
                batch_size=self.batch_size,
            )
        )

        summary_embeddings.append(
            self.embedding_model.encode_candidates(
                summary_texts,
                batch_size=self.batch_size,
            )
        )

        skills_embeddings.append(
            self.embedding_model.encode_candidates(
                skills_texts,
                batch_size=self.batch_size,
            )
        )

        ids.extend(candidate_ids)

        candidate_ids.clear()
        profile_texts.clear()
        headline_texts.clear()
        summary_texts.clear()
        skills_texts.clear()

    def generate(self):

        print("=" * 60)
        print("Generating Candidate Embeddings")
        print("=" * 60)

        candidate_ids = []

        profile_texts = []
        headline_texts = []
        summary_texts = []
        skills_texts = []

        ids = []

        profile_embeddings = []
        headline_embeddings = []
        summary_embeddings = []
        skills_embeddings = []

        for raw_candidate in tqdm(
            self.loader.load_candidates(),
            desc="Preparing Candidate Text",
        ):

            candidate = self.candidate_parser.parse(
                raw_candidate
            )

            candidate_ids.append(
                candidate.candidate_id
            )

            profile_texts.append(
                TextBuilder.build_candidate_text(candidate)
            )

            headline_texts.append(
                candidate.headline or ""
            )

            summary_texts.append(
                candidate.summary or ""
            )

            skills_texts.append(
                ", ".join(
                    skill.name
                    for skill in candidate.skills
                )
            )

            if len(candidate_ids) >= self.batch_size:

                self._encode_batch(
                    candidate_ids,
                    profile_texts,
                    headline_texts,
                    summary_texts,
                    skills_texts,
                    profile_embeddings,
                    headline_embeddings,
                    summary_embeddings,
                    skills_embeddings,
                    ids,
                )

        self._encode_batch(
            candidate_ids,
            profile_texts,
            headline_texts,
            summary_texts,
            skills_texts,
            profile_embeddings,
            headline_embeddings,
            summary_embeddings,
            skills_embeddings,
            ids,
        )

        candidate_embeddings = np.vstack(
            profile_embeddings
        )

        headline_embeddings = np.vstack(
            headline_embeddings
        )

        summary_embeddings = np.vstack(
            summary_embeddings
        )

        skills_embeddings = np.vstack(
            skills_embeddings
        )

        print(f"\nProcessed {len(ids):,} candidates")
        print("\nLoading Job Description...")

        job_text = self.loader.load_job_description()

        job = self.job_parser.parse(job_text)

        job_embedding = self.embedding_model.encode_job(
            TextBuilder.build_job_text(job)
        )

        output_file = (
            self.output_dir /
            "candidate_embeddings.npz"
        )

        print("\nSaving Embeddings...")

        np.savez_compressed(
            output_file,
            candidate_ids=np.asarray(
                ids,
                dtype=object,
            ),
            candidate_embeddings=candidate_embeddings,
            headline_embeddings=headline_embeddings,
            summary_embeddings=summary_embeddings,
            skills_embeddings=skills_embeddings,
            job_embedding=job_embedding,
        )

        print()
        print("=" * 60)
        print("Embedding generation completed successfully.")
        print(f"Candidates Processed : {len(ids):,}")
        print(f"Embedding Dimension : {candidate_embeddings.shape[1]}")
        print(f"Output File         : {output_file}")
        print("=" * 60)


def main():

    generator = EmbeddingGenerator(
        batch_size=64,
    )

    generator.generate()


if __name__ == "__main__":
    main()