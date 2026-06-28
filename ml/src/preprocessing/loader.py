from pathlib import Path
import json

from docx import Document


class DataLoader:

    def __init__(self):
        self.data_path = Path("data/raw")

    def load_candidates(self):

        candidate_file = self.data_path / "candidates.jsonl"

        with open(candidate_file, "r", encoding="utf-8") as file:

            for line in file:

                line = line.strip()

                if not line:
                    continue

                yield json.loads(line)

    def load_job_description(self):

        file = self.data_path / "job_description.docx"

        document = Document(file)

        paragraphs = [
            paragraph.text.strip()
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        return "\n".join(paragraphs)

    def load_schema(self):

        schema_file = self.data_path / "candidate_schema.json"

        with open(schema_file, "r", encoding="utf-8") as file:
            return json.load(file)