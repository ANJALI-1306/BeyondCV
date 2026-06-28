from pathlib import Path
import json

import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)


class ModelEvaluator:

    def __init__(self):

        self.dataset_path = Path(
            "outputs/training/training_dataset.parquet"
        )

        self.model_path = Path(
            "models/ranker_model.pkl"
        )

        self.output_dir = Path(
            "outputs/evaluation"
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def load_dataset(self):

        dataframe = pd.read_parquet(
            self.dataset_path
        )

        ignored = {

            "candidate_id",

            "relevance_label",

            "ranking_score",

            "semantic_norm",

            "skill_norm",

            "experience_norm",

            "career_norm",

            "behaviour_norm",

            "education_norm",

        }

        feature_columns = [

            column

            for column in dataframe.columns

            if column not in ignored

        ]

        X = dataframe[
            feature_columns
        ]

        y = dataframe[
            "relevance_label"
        ]

        return X, y

    def load_model(self):

        return joblib.load(
            self.model_path
        )

    def evaluate(self):

        print("=" * 60)
        print("Loading Model")
        print("=" * 60)

        model = self.load_model()

        X, y = self.load_dataset()

        print()
        print("Generating Predictions...")

        predictions = model.predict(
            X
        )

        accuracy = accuracy_score(
            y,
            predictions,
        )

        report = classification_report(
            y,
            predictions,
            output_dict=True,
        )

        report_text = classification_report(
            y,
            predictions,
        )

        matrix = confusion_matrix(
            y,
            predictions,
        )

        with open(
            self.output_dir /
            "classification_report.txt",
            "w",
        ) as file:

            file.write(
                report_text
            )

        with open(
            self.output_dir /
            "evaluation.json",
            "w",
        ) as file:

            json.dump(
                {
                    "accuracy": accuracy,
                    "classification_report": report,
                },
                file,
                indent=4,
            )

        pd.DataFrame(
            matrix
        ).to_csv(

            self.output_dir /
            "confusion_matrix.csv",

            index=False,

        )

        disp = ConfusionMatrixDisplay(
            confusion_matrix=matrix
        )

        disp.plot()

        plt.tight_layout()

        plt.savefig(

            self.output_dir /
            "confusion_matrix.png",

            dpi=300,

        )

        plt.close()

        print()
        print("=" * 60)
        print("Evaluation Completed")
        print("=" * 60)

        print()
        print(f"Accuracy : {accuracy:.4f}")
        print()
        print(report_text)


def main():

    evaluator = ModelEvaluator()

    evaluator.evaluate()


if __name__ == "__main__":

    main()
