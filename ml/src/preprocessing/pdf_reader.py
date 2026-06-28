from pathlib import Path
from typing import Optional

from pypdf import PdfReader


class PDFReader:
    """
    Reads PDF resumes and returns clean text.
    """

    @staticmethod
    def extract_text(file_path: str) -> str:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        reader = PdfReader(str(path))

        pages = []

        for page in reader.pages:
            try:
                text = page.extract_text()
                if text:
                    pages.append(text)
            except Exception:
                continue

        text = "\n".join(pages)

        text = PDFReader.clean_text(text)

        return text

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