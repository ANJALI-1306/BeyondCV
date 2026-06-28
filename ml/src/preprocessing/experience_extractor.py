import re
from datetime import datetime


class ExperienceExtractor:
    

    MONTHS = {
        "jan": 1,
        "feb": 2,
        "mar": 3,
        "apr": 4,
        "may": 5,
        "jun": 6,
        "jul": 7,
        "aug": 8,
        "sep": 9,
        "oct": 10,
        "nov": 11,
        "dec": 12,
    }

    DATE_PATTERN = re.compile(
        r"(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)?"
        r"\s*"
        r"(?P<start_year>20\d{2}|19\d{2})"
        r"\s*[-–]\s*"
        r"(?P<end>(Present|Current|Now|"
        r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)?\s*(20\d{2}|19\d{2})))",
        re.IGNORECASE,
    )

    @staticmethod
    def calculate_years(text: str) -> float:

        total_months = 0

        matches = ExperienceExtractor.DATE_PATTERN.finditer(text)

        for match in matches:

            start_year = int(match.group("start_year"))

            start_month = match.group("start_month")

            if start_month:
                start_month = ExperienceExtractor.MONTHS[
                    start_month.lower()[:3]
                ]
            else:
                start_month = 1

            end = match.group("end").lower()

            if "present" in end or "current" in end or "now" in end:

                today = datetime.today()

                end_year = today.year
                end_month = today.month

            else:

                year_match = re.search(r"(19|20)\d{2}", end)

                end_year = int(year_match.group())

                month_match = re.search(
                    r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)",
                    end,
                    re.IGNORECASE,
                )

                if month_match:

                    end_month = ExperienceExtractor.MONTHS[
                        month_match.group().lower()[:3]
                    ]

                else:

                    end_month = 1

            months = (end_year - start_year) * 12 + (
                end_month - start_month
            )

            if months > 0:
                total_months += months

        return round(total_months / 12, 1)

    @staticmethod
    def extract(text: str):

        years = ExperienceExtractor.calculate_years(text)

        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        current_company = ""
        current_title = ""

        for i, line in enumerate(lines):

            if re.search(
                r"present|current",
                line,
                re.IGNORECASE,
            ):

                if i >= 2:
                    current_title = lines[i - 2]

                if i >= 1:
                    current_company = lines[i - 1]

                break

        career = []

        if current_company:

            career.append(
                {
                    "company": current_company,
                    "title": current_title,
                    "start_date": "",
                    "end_date": "",
                    "duration_months": int(years * 12),
                    "is_current": True,
                    "industry": "",
                    "company_size": "",
                    "description": "",
                }
            )

        return {
            "years_of_experience": years,
            "current_company": current_company,
            "current_title": current_title,
            "career_history": career,
        }