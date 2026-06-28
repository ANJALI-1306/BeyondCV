from pathlib import Path
from typing import Optional

from docx import Document


class DOCXReader:
    """
    Reads DOCX resumes and returns clean text.
    """

    @staticmethod
    def extract_text(file_path: str) -> str:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        document = Document(str(path))

        paragraphs = []

        for paragraph in document.paragraphs:
            text = paragraph.text.strip()
            if text:
                paragraphs.append(text)

        text = "\n".join(paragraphs)

        return DOCXReader.clean_text(text)

    @staticmethod
    def clean_text(text: Optional[str]) -> str:
        if not text:
            return ""

        text = text.replace("\xa0", " ")
        text = text.replace("\t", " ")
        text = text.replace("\r", "\n")

        lines = []

        for line in text.split("\n"):
            line = line.strip()

            if line:
                lines.append(line)

        return "\n".join(lines)