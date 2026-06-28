import re


class ContactExtractor:
    """
    Extracts candidate contact information from resume text.
    """

    EMAIL_REGEX = re.compile(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    )

    PHONE_REGEX = re.compile(
        r"(\+?\d[\d\s\-\(\)]{8,}\d)"
    )

    LINKEDIN_REGEX = re.compile(
        r"(https?://)?(www\.)?linkedin\.com/in/[A-Za-z0-9\-_]+",
        re.IGNORECASE,
    )

    GITHUB_REGEX = re.compile(
        r"(https?://)?(www\.)?github\.com/[A-Za-z0-9\-_]+",
        re.IGNORECASE,
    )

    @staticmethod
    def extract(text: str) -> dict:

        email = ""
        phone = ""
        linkedin = ""
        github = ""

        email_match = ContactExtractor.EMAIL_REGEX.search(text)
        if email_match:
            email = email_match.group()

        phone_match = ContactExtractor.PHONE_REGEX.search(text)
        if phone_match:
            phone = phone_match.group().strip()

        linkedin_match = ContactExtractor.LINKEDIN_REGEX.search(text)
        if linkedin_match:
            linkedin = linkedin_match.group()

        github_match = ContactExtractor.GITHUB_REGEX.search(text)
        if github_match:
            github = github_match.group()

        return {
            "email": email,
            "phone": phone,
            "linkedin": linkedin,
            "github": github,
        }