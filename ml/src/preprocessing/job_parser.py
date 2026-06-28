import re
from dataclasses import dataclass


@dataclass
class JobDescription:

    raw_text: str

    required_skills: list

    preferred_skills: list

    soft_skills: list

    experience_required: float | None

    title: str

    company: str

    location: str


class JobParser:

    def __init__(self):

        self.skill_keywords = [
            "Python",
            "SQL",
            "Spark",
            "Kafka",
            "Airflow",
            "AWS",
            "Azure",
            "GCP",
            "Machine Learning",
            "Deep Learning",
            "LLMs",
            "LangChain",
            "PyTorch",
            "TensorFlow",
            "Docker",
            "Kubernetes",
            "FastAPI",
            "Flask",
            "React",
            "Node.js"
        ]

    def parse(self, text):

        required = []

        lower_text = text.lower()

        for skill in self.skill_keywords:

            if skill.lower() in lower_text:
                required.append(skill)

        experience = None

        match = re.search(r'(\d+)\s*[-+]?\s*(\d+)?\s*years', text.lower())

        if match:
            experience = float(match.group(1))

        return JobDescription(
            raw_text=text,
            required_skills=required,
            preferred_skills=[],
            soft_skills=[],
            experience_required=experience,
            title="",
            company="",
            location=""
        )