
from pathlib import Path

import pandas as pd


class CandidateRanker:

    def __init__(self):

        self.prediction_file = Path(
            "outputs/predictions/predictions.parquet"
        )

        self.output_dir = Path(
            "outputs/results"
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.output_file = (
            self.output_dir /
            "top100_candidates.csv"
        )

    def load_predictions(self):

        return pd.read_parquet(
            self.prediction_file
        )

    def rank(self):

        dataframe = self.load_predictions()

        dataframe = dataframe.sort_values(

            by=[
                "predicted_label",
                "prediction_score",
            ],

            ascending=[
                False,
                False,
            ],

        )

        top100 = dataframe.head(
            100
        ).copy()

        top100.insert(
            0,
            "rank",
            range(
                1,
                len(top100) + 1,
            ),
        )

        columns = [

            "rank",

            "candidate_id",

            "predicted_label",

            "prediction_score",

        ]

        top100 = top100[
            columns
        ]

        top100.to_csv(

            self.output_file,

            index=False,

        )

        print("=" * 60)
        print("Top 100 Candidates Generated")
        print("=" * 60)
        print()

        print(top100.head(20))

        print()

        print(
            f"Saved to: {self.output_file}"
        )


def main():

    ranker = CandidateRanker()

    ranker.rank()


if __name__ == "__main__":

    main()
