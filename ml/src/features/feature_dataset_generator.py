from pathlib import Path

import pandas as pd
from tqdm import tqdm

from src.features.feature_generator import FeatureGenerator
from src.preprocessing.candidate_parser import CandidateParser
from src.preprocessing.job_parser import JobParser
from src.preprocessing.loader import DataLoader


class FeatureDatasetGenerator:

    def __init__(
        self,
        output_file: str = "outputs/features/features.parquet",
    ):

        self.output_file = Path(output_file)
        self.output_file.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.loader = DataLoader()
        self.parser = CandidateParser()
        self.job_parser = JobParser()
        self.feature_generator = FeatureGenerator()

    def generate(self):

        print("=" * 60)
        print("Generating Feature Dataset")
        print("=" * 60)

        job = self.job_parser.parse(
            self.loader.load_job_description()
        )

        rows = []

        for raw_candidate in tqdm(
            self.loader.load_candidates(),
            desc="Generating Features",
        ):

            candidate = self.parser.parse(
                raw_candidate
            )

            features = self.feature_generator.generate(
                candidate,
                job,
            )

            features["candidate_id"] = (
                candidate.candidate_id
            )

            rows.append(features)

        dataframe = pd.DataFrame(rows)

        dataframe.to_parquet(
            self.output_file,
            index=False,
        )

        print()
        print("=" * 60)
        print("Feature Dataset Generated Successfully")
        print(f"Candidates : {len(dataframe):,}")
        print(f"Features   : {len(dataframe.columns)}")
        print(f"Saved To   : {self.output_file}")
        print("=" * 60)


def main():

    generator = FeatureDatasetGenerator()

    generator.generate()


if __name__ == "__main__":
    main()
    