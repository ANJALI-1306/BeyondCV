
from pathlib import Path

import joblib
import pandas as pd


class FeatureImportanceGenerator:

    def __init__(self):

        self.model_path = Path(
            "models/ranker_model.pkl"
        )

        self.output_dir = Path(
            "outputs/explainability"
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.output_file = (
            self.output_dir /
            "feature_importance.csv"
        )

    def load_model(self):

        return joblib.load(
            self.model_path
        )

    def generate(self):

        print("=" * 60)
        print("Loading Model")
        print("=" * 60)

        model = self.load_model()

        importance = pd.DataFrame(
            {
                "feature": model.feature_name_,
                "importance": model.feature_importances_,
            }
        )

        importance = importance.sort_values(
            by="importance",
            ascending=False,
        )

        importance["importance_percent"] = (
            importance["importance"]
            /
            importance["importance"].sum()
            * 100
        ).round(2)

        importance.to_csv(
            self.output_file,
            index=False,
        )

        print()
        print("=" * 60)
        print("Feature Importance Saved")
        print(self.output_file)
        print("=" * 60)

        print()
        print(importance.head(20))

        return importance


def main():

    generator = FeatureImportanceGenerator()

    generator.generate()


if __name__ == "__main__":

    main()
