import re


class EducationExtractor:
    

    DEGREES = [
        "b.tech",
        "btech",
        "b.e",
        "be",
        "b.sc",
        "bsc",
        "m.tech",
        "mtech",
        "m.e",
        "me",
        "m.sc",
        "msc",
        "mba",
        "phd",
        "bca",
        "mca",
    ]

    INSTITUTE_KEYWORDS = [
        "university",
        "college",
        "institute",
        "iit",
        "nit",
        "school"
    ]

    CGPA_PATTERN = re.compile(
        r"(cgpa|gpa)\s*[:\-]?\s*(\d+(\.\d+)?)",
        re.IGNORECASE,
    )

    YEAR_PATTERN = re.compile(
        r"(19|20)\d{2}"
    )

    @staticmethod
    def extract(text: str):

        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        degree = ""
        institute = ""
        cgpa = ""
        start_year = None
        end_year = None

        for line in lines:

            lower = line.lower()

            if not degree:

                for d in EducationExtractor.DEGREES:

                    if d in lower:
                        degree = line
                        break

            if not institute:

                for keyword in EducationExtractor.INSTITUTE_KEYWORDS:

                    if keyword in lower:
                        institute = line
                        break

            if not cgpa:

                match = EducationExtractor.CGPA_PATTERN.search(line)

                if match:
                    cgpa = match.group(2)

        years = EducationExtractor.YEAR_PATTERN.findall(text)

        year_matches = re.findall(
            r"(19|20)\d{2}",
            text
        )

        full_years = re.findall(
            r"(?:19|20)\d{2}",
            text
        )

        if len(full_years) >= 2:

            start_year = int(full_years[0])

            end_year = int(full_years[1])

        education = []

        if degree or institute:

            education.append(
                {
                    "institution": institute,
                    "degree": degree,
                    "field_of_study": "",
                    "start_year": start_year,
                    "end_year": end_year,
                    "grade": cgpa,
                    "tier": "",
                }
            )

        return education