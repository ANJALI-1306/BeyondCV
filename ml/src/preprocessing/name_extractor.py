import re


class NameExtractor:
  

    INVALID_WORDS = {
        "resume",
        "curriculum",
        "vitae",
        "email",
        "phone",
        "mobile",
        "contact",
        "linkedin",
        "github",
        "portfolio",
        "address",
        "summary",
        "objective",
        "profile",
    }

    @staticmethod
    def extract(text: str) -> str:

        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        for line in lines[:10]:

            if len(line) > 40:
                continue

            if any(char.isdigit() for char in line):
                continue

            lower = line.lower()

            if any(word in lower for word in NameExtractor.INVALID_WORDS):
                continue

            words = re.findall(r"[A-Za-z]+", line)

            if len(words) >= 2 and len(words) <= 4:

                if all(word[0].isupper() for word in words):
                    return " ".join(words)

        return ""