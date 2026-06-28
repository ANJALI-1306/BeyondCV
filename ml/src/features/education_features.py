import re


class EducationFeatures:

    def __init__(self):

        self.degree_score = {
            "phd": 5,
            "doctorate": 5,
            "m.tech": 4,
            "m.e.": 4,
            "ms": 4,
            "mba": 4,
            "b.tech": 3,
            "b.e.": 3,
            "bsc": 2,
            "b.sc": 2,
            "bca": 2,
            "diploma": 1,
        }

        self.tier_score = {
            "tier_1": 3,
            "tier_2": 2,
            "tier_3": 1,
        }

    def highest_education(self, candidate):

        if not candidate.education:
            return None

        return candidate.education[0]

    def degree_score_feature(self, candidate):

        education = self.highest_education(candidate)

        if education is None:
            return 0

        degree = education.degree.lower()

        for key, value in self.degree_score.items():

            if key in degree:
                return value

        return 0

    def institution_tier(self, candidate):

        education = self.highest_education(candidate)

        if education is None:
            return 0

        return self.tier_score.get(
            education.tier.lower(),
            0,
        )

    def cgpa_score(self, candidate):

        education = self.highest_education(candidate)

        if education is None:
            return 0.0

        match = re.search(
            r"\d+(\.\d+)?",
            education.grade,
        )

        if match:
            return float(match.group())

        return 0.0

    def field_match(self, candidate, job):

        education = self.highest_education(candidate)

        if education is None:
            return 0

        return int(
            education.field_of_study.lower()
            in job.raw_text.lower()
        )

    def generate(self, candidate, job):

        return {
            "degree_score": self.degree_score_feature(candidate),
            "institution_tier": self.institution_tier(candidate),
            "cgpa_score": self.cgpa_score(candidate),
            "field_match": self.field_match(candidate, job),
        }