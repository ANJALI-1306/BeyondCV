from pathlib import Path

import numpy as np
import pandas as pd


class PseudoLabelGenerator:

    def __init__(self):

        self.input_file = Path(
            "outputs/features/features.parquet"
        )

        self.output_dir = Path(
            "outputs/training"
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def normalize(self, series):

        minimum = series.min()

        maximum = series.max()

        if maximum == minimum:

            return pd.Series(
                np.zeros(len(series)),
                index=series.index,
            )

        return (
            series - minimum
        ) / (
            maximum - minimum
        )

    def generate(self):

        df = pd.read_parquet(
            self.input_file
        )

        df["semantic_norm"] = self.normalize(
            df["semantic_score"]
        )

        df["skill_norm"] = self.normalize(
            df["required_skill_coverage"]
        )

        df["experience_norm"] = self.normalize(
            df["total_experience"]
        )

        df["career_norm"] = self.normalize(
            df["career_growth_score"]
        )

        behaviour_score = (

            df["profile_completeness"]

            + df["github_activity_score"].clip(lower=0)

            + df["interview_completion_rate"] * 100

            + df["offer_acceptance_rate"] * 100

        )

        df["behaviour_norm"] = self.normalize(
            behaviour_score
        )

        education_score = (

            df["degree_score"]

            + df["institution_tier"]

            + df["cgpa_score"]

        )

        df["education_norm"] = self.normalize(
            education_score
        )

        df["ranking_score"] = (

            0.35 * df["semantic_norm"]

            + 0.25 * df["skill_norm"]

            + 0.15 * df["experience_norm"]

            + 0.10 * df["career_norm"]

            + 0.10 * df["behaviour_norm"]

            + 0.05 * df["education_norm"]

        )

        df["relevance_label"] = pd.qcut(

            df["ranking_score"],

            q=5,

            labels=[0, 1, 2, 3, 4]

        ).astype(int)

        output_file = self.output_dir / "training_dataset.parquet"

        df.to_parquet(
            output_file,
            index=False,
        )

        print("=" * 60)
        print("Pseudo Labels Generated Successfully")
        print("=" * 60)
        print(df["relevance_label"].value_counts().sort_index())
        print()
        print(f"Saved to: {output_file}")


def main():

    generator = PseudoLabelGenerator()

    generator.generate()


if __name__ == "__main__":

    main()