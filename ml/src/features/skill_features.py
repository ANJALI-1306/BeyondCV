from statistics import mean


class SkillFeatures:

    def candidate_skill_set(self, candidate):

        return {
            skill.name.lower()
            for skill in candidate.skills
        }

    def job_skill_set(self, job):

        return {
            skill.lower()
            for skill in job.required_skills
        }

    def required_skill_coverage(self, candidate, job):

        candidate_skills = self.candidate_skill_set(candidate)

        required_skills = self.job_skill_set(job)

        if not required_skills:
            return 0.0

        matched = candidate_skills & required_skills

        return round(
            len(matched) / len(required_skills),
            2,
        )

    def missing_skills(self, candidate, job):

        candidate_skills = self.candidate_skill_set(candidate)

        required_skills = self.job_skill_set(job)

        return sorted(
            required_skills - candidate_skills
        )

    def matched_skills(self, candidate, job):

        candidate_skills = self.candidate_skill_set(candidate)

        required_skills = self.job_skill_set(job)

        return sorted(
            candidate_skills & required_skills
        )

    def average_skill_proficiency(self, candidate):

        proficiency_map = {
            "beginner": 1,
            "intermediate": 2,
            "advanced": 3,
        }

        scores = [
            proficiency_map.get(
                skill.proficiency.lower(),
                0,
            )
            for skill in candidate.skills
            if skill.proficiency
        ]

        if not scores:
            return 0.0

        return round(
            mean(scores),
            2,
        )

    def total_endorsements(self, candidate):

        return sum(
            skill.endorsements
            for skill in candidate.skills
        )

    def average_skill_duration(self, candidate):

        durations = [
            skill.duration_months
            for skill in candidate.skills
            if skill.duration_months > 0
        ]

        if not durations:
            return 0.0

        return round(
            mean(durations),
            2,
        )

    def generate(self, candidate, job):

        return {
            "required_skill_coverage": self.required_skill_coverage(
                candidate,
                job,
            ),
            "matched_skill_count": len(
                self.matched_skills(
                    candidate,
                    job,
                )
            ),
            "missing_skill_count": len(
                self.missing_skills(
                    candidate,
                    job,
                )
            ),
            "avg_skill_proficiency": self.average_skill_proficiency(
                candidate,
            ),
            "total_endorsements": self.total_endorsements(
                candidate,
            ),
            "avg_skill_duration": self.average_skill_duration(
                candidate,
            ),
        }