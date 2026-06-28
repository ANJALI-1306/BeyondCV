
from pathlib import Path

import joblib
import pandas as pd


class Predictor:

    def __init__(self):

        self.model_path = Path(
            "models/ranker_model.pkl"
        )

        self.feature_path = Path(
           "outputs/training/training_dataset.parquet"
        )

        self.output_dir = Path(
            "outputs/predictions"
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.output_file = (
            self.output_dir /
            "predictions.parquet"
        )

        self._LEAKAGE_COLUMNS = {
            "ranking_score",
            "semantic_norm",
            "skill_norm",
            "experience_norm",
            "career_norm",
            "behaviour_norm",
            "education_norm",
        }

    def load_model(self):

        return joblib.load(
            self.model_path
        )

    def load_features(self):

        return pd.read_parquet(
            self.feature_path
        )

    def prepare_features(
        self,
        dataframe,
    ):

        ignored = {
            "candidate_id",
            "relevance_label",
        } | self._LEAKAGE_COLUMNS

        feature_columns = [

            column

            for column in dataframe.columns

            if column not in ignored

        ]

        return dataframe[
            feature_columns
        ]

    def predict(self):

        print("=" * 60)
        print("Loading Model")
        print("=" * 60)

        model = self.load_model()

        dataframe = self.load_features()

        X = self.prepare_features(
            dataframe
        )

        print()
        print("Generating Predictions...")

        probabilities = model.predict_proba(
            X
        )

        dataframe["prediction_score"] = probabilities.max(
            axis=1
        )

        dataframe["predicted_label"] = model.predict(
            X
        )

        dataframe = dataframe.sort_values(
            by="prediction_score",
            ascending=False,
        )

        dataframe.to_parquet(
            self.output_file,
            index=False,
        )

        print()
        print("=" * 60)
        print("Predictions Saved")
        print(self.output_file)
        print("=" * 60)

        print()
        print(
            dataframe[
                [
                    "candidate_id",
                    "prediction_score",
                    "predicted_label",
                ]
            ].head(10)
        )


def main():

    predictor = Predictor()

    predictor.predict()


if __name__ == "__main__":

    main()
