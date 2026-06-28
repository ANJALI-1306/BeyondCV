from pathlib import Path

from src.preprocessing.resume_parser import ResumeParser
from src.preprocessing.name_extractor import NameExtractor
from src.preprocessing.contact_extractor import ContactExtractor
from src.preprocessing.skill_extractor import SkillExtractor
from src.preprocessing.experience_extractor import ExperienceExtractor
from src.preprocessing.education_extractor import EducationExtractor


class CandidateBuilder:


    def __init__(self):
        self.resume_parser = ResumeParser()

    def build(self, file_path: str):

        resume_text = self.resume_parser.parse(file_path)

        name = NameExtractor.extract(resume_text)

        contacts = ContactExtractor.extract(resume_text)

        skills = SkillExtractor.extract(resume_text)

        experience = ExperienceExtractor.extract(resume_text)

        education = EducationExtractor.extract(resume_text)

        headline = experience["current_title"]

        if not headline:
            headline = "Professional"

        candidate = {
            "candidate_id": f"candidate_{Path(file_path).stem}",
            "profile": {
                "name": name,
                "headline": headline,
                "summary": resume_text[:800],
                "years_of_experience": experience["years_of_experience"],
                "current_title": experience["current_title"],
                "current_company": experience["current_company"],
                "current_industry": "",
                "email": contacts["email"],
                "phone": contacts["phone"],
                "linkedin": contacts["linkedin"],
                "github": contacts["github"]
            },
            "skills": skills,
            "education": education,
            "career_history": experience["career_history"],
            "certifications": [],
            "languages": [],
            "redrob_signals": {}
        }

        return candidate