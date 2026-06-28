from statistics import mean


class CareerFeatures:

    def __init__(self):

        self.role_level = {
            "intern": 1,
            "trainee": 1,
            "associate": 2,
            "engineer": 3,
            "developer": 3,
            "analyst": 3,
            "senior": 4,
            "lead": 5,
            "manager": 6,
            "architect": 7,
            "principal": 8,
            "director": 9,
            "head": 10,
            "vp": 11,
            "cto": 12,
        }

    def average_tenure(self, candidate):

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

    def current_role_level(self, candidate):

        title = candidate.current_title.lower()

        for role, level in self.role_level.items():

            if role in title:
                return level

        return 0

    def job_hopping_score(self, candidate):

        if len(candidate.career_history) <= 1:
            return 0

        avg = self.average_tenure(candidate)

        if avg >= 36:
            return 0

        if avg >= 24:
            return 1

        if avg >= 12:
            return 2

        return 3

    def career_stability_score(self, candidate):

        avg = self.average_tenure(candidate)

        if avg >= 48:
            return 5

        if avg >= 36:
            return 4

        if avg >= 24:
            return 3

        if avg >= 12:
            return 2

        return 1

    def leadership_progression(self, candidate):

        score = 0

        leadership_roles = {
            "lead",
            "manager",
            "architect",
            "director",
            "head",
        }

        for job in candidate.career_history:

            title = job.title.lower()

            if any(
                role in title
                for role in leadership_roles
            ):
                score += 1

        return score

    def career_growth_score(self, candidate):

        if len(candidate.career_history) < 2:
            return 0

        first_title = candidate.career_history[-1].title.lower()
        current_title = candidate.career_history[0].title.lower()

        first_level = 0
        current_level = 0

        for role, level in self.role_level.items():

            if role in first_title:
                first_level = level

            if role in current_title:
                current_level = level

        return max(
            current_level - first_level,
            0,
        )

    def generate(self, candidate, job):

        return {
            "average_tenure": self.average_tenure(candidate),
            "current_role_level": self.current_role_level(candidate),
            "job_hopping_score": self.job_hopping_score(candidate),
            "career_stability_score": self.career_stability_score(candidate),
            "leadership_progression": self.leadership_progression(candidate),
            "career_growth_score": self.career_growth_score(candidate),
        }