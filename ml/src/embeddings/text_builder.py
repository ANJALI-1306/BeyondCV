from __future__ import annotations

from src.preprocessing.candidate import Candidate
from src.preprocessing.job_parser import JobDescription


class TextBuilder:

    @staticmethod
    def build_candidate_text(candidate: Candidate) -> str:

        sections = []

        if candidate.headline:
            sections.append(candidate.headline)

        if candidate.summary:
            sections.append(candidate.summary)

        profile = []

        if candidate.current_title:
            profile.append(f"Current Title: {candidate.current_title}")

        if candidate.current_company:
            profile.append(f"Company: {candidate.current_company}")

        if candidate.current_industry:
            profile.append(f"Industry: {candidate.current_industry}")

        if candidate.years_of_experience:
            profile.append(
                f"Experience: {candidate.years_of_experience:.1f} years"
            )

        if profile:
            sections.append("\n".join(profile))

        if candidate.skills:

            skills = []

            for skill in candidate.skills:

                text = skill.name

                if skill.proficiency:
                    text += f" ({skill.proficiency})"

                skills.append(text)

            sections.append(
                "Skills:\n" + "\n".join(skills)
            )

        if candidate.education:

            education = []

            for edu in candidate.education:

                text = (
                    f"{edu.degree} in {edu.field_of_study}"
                )

                if edu.institution:
                    text += f" | {edu.institution}"

                if edu.tier:
                    text += f" | {edu.tier}"

                education.append(text)

            sections.append(
                "Education:\n" + "\n".join(education)
            )

        if candidate.career_history:

            career = []

            for job in candidate.career_history:

                text = (
                    f"{job.title} at {job.company}"
                )

                if job.industry:
                    text += f" | {job.industry}"

                if job.description:
                    text += (
                        f"\n{job.description}"
                    )

                career.append(text)

            sections.append(
                "Career History:\n\n".join(career)
            )

        if candidate.certifications:

            certifications = []

            for cert in candidate.certifications:

                text = cert.name

                if cert.issuer:
                    text += f" ({cert.issuer})"

                certifications.append(text)

            sections.append(
                "Certifications:\n"
                + "\n".join(certifications)
            )

        if candidate.languages:

            languages = []

            for language in candidate.languages:

                text = language.language

                if language.proficiency:
                    text += (
                        f" ({language.proficiency})"
                    )

                languages.append(text)

            sections.append(
                "Languages:\n"
                + "\n".join(languages)
            )

        return "\n\n".join(sections)

    @staticmethod
    def build_job_text(job: JobDescription) -> str:

        sections = []

        if job.title:
            sections.append(job.title)

        if job.company:
            sections.append(f"Company: {job.company}")

        if job.location:
            sections.append(f"Location: {job.location}")

        if job.raw_text:
            sections.append(job.raw_text)

        if job.required_skills:
            sections.append(
                "Required Skills:\n"
                + "\n".join(job.required_skills)
            )

        if job.preferred_skills:
            sections.append(
                "Preferred Skills:\n"
                + "\n".join(job.preferred_skills)
            )

        if job.soft_skills:
            sections.append(
                "Soft Skills:\n"
                + "\n".join(job.soft_skills)
            )

        if job.experience_required is not None:
            sections.append(
                f"Experience Required: {job.experience_required} years"
            )

        return "\n\n".join(sections)