from pathlib import Path


class TextReader:
    

    @staticmethod
    def extract_text(file_path: str) -> str:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        with open(path, "r", encoding="utf-8", errors="ignore") as file:
            text = file.read()

        return TextReader.clean_text(text)

    @staticmethod
    def clean_text(text: str) -> str:
        text = text.replace("\xa0", " ")
        text = text.replace("\t", " ")
        text = text.replace("\r", "\n")

        lines = []

        for line in text.split("\n"):
            line = line.strip()

            if line:
                lines.append(line)

        return "\n".join(lines)