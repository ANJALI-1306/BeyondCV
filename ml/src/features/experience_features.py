from statistics import mean


class ExperienceFeatures:

    def __init__(self):

        self.leadership_titles = {
            "lead",
            "manager",
            "architect",
            "director",
            "principal",
            "head",
        }

    def total_experience(self, candidate):

        return candidate.years_of_experience

    def career_history_count(self, candidate):

        return len(candidate.career_history)

    def average_job_duration(self, candidate):

        durations = [
            job.duration_months
            for job in candidate.career_history
            if job.duration_months > 0
        ]

        if not durations:
            return 0.0

        return round(
            mean(durations),
            2,
        )

    def current_role_match(self, candidate, job):

        title = candidate.current_title.lower()

        if not job.required_skills:
            return 0.0

        matches = sum(
            1
            for skill in job.required_skills
            if skill.lower() in title
        )

        return round(
            matches / len(job.required_skills),
            2,
        )

    def industry_match(self, candidate, job):

        if not candidate.current_industry:
            return 0

        return int(
            candidate.current_industry.lower()
            in job.raw_text.lower()
        )

    def current_company_size(self, candidate):

        if not candidate.career_history:
            return "Unknown"

        return candidate.career_history[0].company_size

    def leadership_score(self, candidate):

        score = 0

        for job in candidate.career_history:

            title = job.title.lower()

            if any(
                keyword in title
                for keyword in self.leadership_titles
            ):
                score += 1

        return score

    def current_employment(self, candidate):

        if not candidate.career_history:
            return 0

        return int(
            candidate.career_history[0].is_current
        )

    def generate(self, candidate, job):

        return {
            "total_experience": self.total_experience(candidate),
            "career_history_count": self.career_history_count(candidate),
            "average_job_duration": self.average_job_duration(candidate),
            "current_role_match": self.current_role_match(candidate, job),
            "industry_match": self.industry_match(candidate, job),
            "leadership_score": self.leadership_score(candidate),
            "current_employment": self.current_employment(candidate),
        }