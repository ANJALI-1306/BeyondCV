import joblib
import lightgbm as lgb
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from pathlib import Path


class RankerTrainer:

    def __init__(self):
        self.model_dir = Path("models")
        self.model_dir.mkdir(parents=True, exist_ok=True)
        self.model_path = self.model_dir / "ranker_model.pkl"
        self.dataset_path = Path("outputs/training/training_dataset.parquet")
        self._LEAKAGE_COLUMNS = {
            "ranking_score",
            "semantic_norm",
            "skill_norm",
            "experience_norm",
            "career_norm",
            "behaviour_norm",
            "education_norm",
        }

    def load_dataset(self):
        return pd.read_parquet(self.dataset_path)

    def prepare_dataset(self, dataframe):
        # Exclude candidate_id, relevance_label, and leakage columns from features
        ignored = {
            "candidate_id",
            "relevance_label",
        } | self._LEAKAGE_COLUMNS

        print(f"DEBUG: Original dataframe columns count: {len(dataframe.columns)}")
        print(f"DEBUG: Original dataframe columns: {dataframe.columns.tolist()}")
        print(f"DEBUG: Ignored columns: {sorted(list(ignored))}")

        feature_columns = [
            col for col in dataframe.columns if col not in ignored
        ]
        X = dataframe[feature_columns]
        y = dataframe["relevance_label"]
        print(f"DEBUG: Filtered feature columns (count: {len(feature_columns)}): {feature_columns}")
        return X, y, feature_columns

    def split_dataset(self, X, y, test_size=0.2, random_state=42):
        return train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=y)

    def build_model(self):
        model = lgb.LGBMClassifier(
            objective="multiclass",
            num_class=5,
            boosting_type="gbdt",
            learning_rate=0.05,
            n_estimators=500,
            num_leaves=63,
            max_depth=-1,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            n_jobs=-1,
        )
        return model

    def save_model(self, model):
        joblib.dump(model, self.model_path)

        print()
        print("=" * 60)
        print("Model Saved Successfully")
        print(self.model_path)
        print("=" * 60)

    def feature_importance(self, model, feature_columns):
        # Use model.feature_name_ which are the actual features used by LGBM
        actual_features_used = model.feature_name_
        importance = pd.DataFrame(
            {"feature": actual_features_used, "importance": model.feature_importances_}
        )

        importance = importance.sort_values(by="importance", ascending=False)

        importance.to_csv(
            self.model_dir / "feature_importance.csv", index=False
        )

        print()
        print("=" * 60)
        print("Top 20 Important Features (from trained model)")
        print("=" * 60)

        print(importance.head(20))

        # Verify no leakage features appear in feature importance
        for col in self._LEAKAGE_COLUMNS:
            if col in importance["feature"].values: # Check against the actual features used by the model
                raise Exception(f"Leakage feature '{col}' found in feature importance after training!")

        return importance

    def run(self):
        dataframe = self.load_dataset()

        X, y, feature_columns = self.prepare_dataset(dataframe)

        # Sanity check: Verify leakage removal from feature_columns before training
        for col in self._LEAKAGE_COLUMNS:
            if col in feature_columns:
                print(f"ERROR: Leakage feature '{col}' found in feature_columns before training!")
                raise Exception(f"Leakage feature '{col}' found in feature_columns before training!")

        X_train, X_test, y_train, y_test = self.split_dataset(X, y)

        print("=" * 60)
        print("Training LightGBM Ranker")
        print("=" * 60)

        # Sanity checks before training
        print("Training Samples   :", len(X_train))
        print("Testing Samples    :", len(X_test))
        print("Number of Features :", len(feature_columns))
        print("Feature Names:")
        for col in feature_columns:
            print(f"- {col}")
        print("=" * 60)

        model = self.build_model()

        model.fit(
            X_train,
            y_train,
            eval_set=[(X_test, y_test)],
            eval_metric="multi_logloss",
        )

        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)

        print()
        print(f"Validation Accuracy : {accuracy:.4f}")
        print()

        print(classification_report(y_test, predictions))

        self.feature_importance(model, feature_columns)
        self.save_model(model)


def main():
    trainer = RankerTrainer()
    trainer.run()


if __name__ == "__main__":
    main()
