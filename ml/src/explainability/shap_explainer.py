from pathlib import Path
import pickle

import joblib
import pandas as pd
import shap
import matplotlib.pyplot as plt
import numpy as np # Import numpy


class SHAPExplainer:

    def __init__(self):

        self.model_path = Path(
            "models/ranker_model.pkl"
        )

        self.dataset_path = Path(
            "outputs/training/training_dataset.parquet"
        )

        self.output_dir = Path(
            "outputs/explainability"
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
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

    def load_dataset(self):

        return pd.read_parquet(
            self.dataset_path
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

        X = dataframe[
            feature_columns
        ]

        candidate_ids = dataframe[
            "candidate_id"
        ]

        return X, candidate_ids

    def generate(self):

        print("=" * 60)
        print("Loading Model")
        print("=" * 60)

        model = self.load_model()

        dataframe = self.load_dataset()

        X, candidate_ids = self.prepare_features(
            dataframe
        )


        sample_size = min(1000, len(X))

        sample_index = X.sample(
            n=sample_size,
            random_state=42,
        ).index

        X = X.loc[sample_index].reset_index(drop=True)

        candidate_ids = candidate_ids.loc[sample_index].reset_index(drop=True)

        print()
        print("Generating SHAP values...")

        explainer = shap.TreeExplainer(
            model
        )

        shap_values = explainer.shap_values(
            X
        )

        # Enhanced debug prints to confirm the structure of shap_values
        print(f"DEBUG: Initial shap_values type: {type(shap_values)}")
        if isinstance(shap_values, list):
            print(f"DEBUG: Initial shap_values is a list. Length: {len(shap_values)}")
            if len(shap_values) > 0:
                print(f"DEBUG: Initial shap_values[0] type: {type(shap_values[0])}, shape: {getattr(shap_values[0], 'shape', 'N/A')}")
        elif isinstance(shap_values, np.ndarray):
            print(f"DEBUG: Initial shap_values is an ndarray. Shape: {shap_values.shape}, ndim: {shap_values.ndim}")
        print(f"DEBUG: Type of explainer.expected_value: {type(explainer.expected_value)}")

        with open(
            self.output_dir /
            "shap_values.pkl",
            "wb",
        ) as file:

            pickle.dump(
                shap_values,
                file,
            )

        print()
        print("=" * 60)
        print("Generating Summary Plot")
        print("=" * 60)

        if isinstance(shap_values, list):
            values = shap_values[0] # For multi-output, take the first class
        elif isinstance(shap_values, np.ndarray) and shap_values.ndim == 3:
            values = shap_values[:, :, 0] # For 3D array (samples, features, classes), take the first class
        else:
            values = shap_values # For single output, it's already (samples, features)

        # Moved importance calculation here, after 'values' and 'X' are defined
        importance = pd.DataFrame({
            "feature": X.columns,
            "importance": np.abs(values).mean(axis=0),
        })

        importance = importance.sort_values(
            by="importance",
            ascending=False,
        )

        importance.to_csv(
            self.output_dir /
            "shap_feature_importance.csv",
            index=False,
        )

        print()
        print("Top 20 SHAP Features")
        print(
            importance.head(20)
        )


        plt.figure(
            figsize=(12,8)
        )

        shap.summary_plot(

            values,

            X,

            show=False,

        )

        plt.tight_layout()

        plt.savefig(

            self.output_dir /
            "summary_plot.png",

            dpi=300,

        )

        plt.close()

        print()
        print("=" * 60)
        print("Generating Bar Plot")
        print("=" * 60)

        plt.figure(
            figsize=(10,6)
        )

        shap.summary_plot(

            values,

            X,

            plot_type="bar",

            show=False,

        )

        plt.tight_layout()

        plt.savefig(

            self.output_dir /
            "global_feature_importance.png",

            dpi=300,

        )

        plt.close()

        print()
        print("=" * 60)
        print("Generating Candidate Explanation")
        print("=" * 60)

        # Create a full Explanation object using explainer(X) if available, otherwise fallback
        try:
            full_explanation = explainer(X)
            # Select the explanation for the first sample and the first class
            single_instance_class_explanation = full_explanation[0, :, 0]

            print(f"DEBUG: Waterfall Explanation values type: {type(single_instance_class_explanation.values)}, shape: {getattr(single_instance_class_explanation.values, 'shape', 'N/A')}")
            print(f"DEBUG: Waterfall Explanation base_values type: {type(single_instance_class_explanation.base_values)}, value: {single_instance_class_explanation.base_values}")
            print(f"DEBUG: Waterfall Explanation data type: {type(single_instance_class_explanation.data)}, shape: {getattr(single_instance_class_explanation.data, 'shape', 'N/A')}")
            print(f"DEBUG: Waterfall Explanation feature_names type: {type(single_instance_class_explanation.feature_names)}, length: {len(single_instance_class_explanation.feature_names)}")

            shap.plots.waterfall(
                single_instance_class_explanation,
                show=False,
            )
        except TypeError: # Fallback if explainer(X) does not work or is not expected
            print("DEBUG: explainer(X) failed, falling back to manual Explanation construction.")
            waterfall_values = None
            waterfall_base_value = None

            if isinstance(shap_values, list):
                # Case 1: shap_values is a list of arrays (each of shape (num_samples, num_features))
                # Take the SHAP values for the first instance of the first class
                waterfall_values = shap_values[0][0]
                # Take the base value for the first class (expected_value might be list or scalar)
                waterfall_base_value = explainer.expected_value[0] if isinstance(explainer.expected_value, list) else explainer.expected_value
            elif isinstance(shap_values, np.ndarray) and shap_values.ndim == 3:
                # Case 2: shap_values is a 3D numpy array (num_samples, num_features, num_classes)
                # Take the SHAP values for the first instance, all features, for the first class
                waterfall_values = shap_values[0, :, 0]
                # Take the base value for the first class
                waterfall_base_value = explainer.expected_value[0] if isinstance(explainer.expected_value, list) else explainer.expected_value
            else:
                # Case 3: shap_values is a 2D numpy array (num_samples, num_features) for single output
                # Take the SHAP values for the first instance
                waterfall_values = shap_values[0]
                waterfall_base_value = explainer.expected_value

            print(f"DEBUG: Final Waterfall values type: {type(waterfall_values)}, shape: {getattr(waterfall_values, 'shape', 'N/A')}")
            print(f"DEBUG: Final Waterfall base_values type: {type(waterfall_base_value)}, value: {waterfall_base_value}")
            print(f"DEBUG: X.iloc[0] type: {type(X.iloc[0])}, shape: {getattr(X.iloc[0], 'shape', 'N/A')}")
            print(f"DEBUG: X.columns type: {type(X.columns)}, length: {len(X.columns)}")


            shap.plots.waterfall(
                shap.Explanation(
                    values=waterfall_values,
                    base_values=waterfall_base_value,
                    data=X.iloc[0],
                    feature_names=X.columns.tolist(), # Convert to list for feature_names
                ),
                show=False,
            )


        plt.tight_layout()

        plt.savefig(

            self.output_dir /
            f"{candidate_ids.iloc[0]}_waterfall.png",

            dpi=300,

        )

        plt.close()

        print()
        print("=" * 60)
        print("Explainability Generated")
        print("=" * 60)

        print()

        print(self.output_dir)


def main():

    explainer = SHAPExplainer()

    explainer.generate()


if __name__ == "__main__":

    main()
