from pathlib import Path

from src.preprocessing.pdf_reader import PDFReader
from src.preprocessing.docx_reader import DOCXReader
from src.preprocessing.text_reader import TextReader


class ResumeParser:
    

    SUPPORTED_FORMATS = {
        ".pdf": PDFReader,
        ".docx": DOCXReader,
        ".txt": TextReader,
    }

    def parse(self, file_path: str) -> str:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"Resume not found: {file_path}")

        extension = path.suffix.lower()

        if extension not in self.SUPPORTED_FORMATS:
            raise ValueError(
                f"Unsupported resume format: {extension}"
            )

        reader = self.SUPPORTED_FORMATS[extension]

        resume_text = reader.extract_text(file_path)

        if not resume_text.strip():
            raise ValueError("Unable to extract text from resume.")

        return resume_text