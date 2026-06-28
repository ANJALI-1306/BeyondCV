from src.features.behaviour_features import BehaviourFeatures
from src.features.career_features import CareerFeatures
from src.features.education_features import EducationFeatures
from src.features.experience_features import ExperienceFeatures
from src.features.semantic_features import SemanticFeatures
from src.features.skill_features import SkillFeatures


class FeatureGenerator:

    def __init__(self):

        self.skill = SkillFeatures()
        self.experience = ExperienceFeatures()
        self.behaviour = BehaviourFeatures()
        self.education = EducationFeatures()
        self.career = CareerFeatures()
        self.semantic = SemanticFeatures()

    def generate(
        self,
        candidate,
        job,
    ):

        features = {}

        features["years_experience"] = candidate.years_of_experience
        features["num_skills"] = len(candidate.skills)
        features["num_languages"] = len(candidate.languages)
        features["num_certifications"] = len(candidate.certifications)
        features["career_history_count"] = len(candidate.career_history)

        features["avg_skill_proficiency"] = (
            self.skill.average_skill_proficiency(candidate)
        )

        features["total_endorsements"] = (
            self.skill.total_endorsements(candidate)
        )

        features["avg_skill_duration"] = (
            self.skill.average_skill_duration(candidate)
        )

        features["profile_completeness"] = (
            candidate.redrob_signals.profile_completeness_score
        )

        features["github_activity_score"] = (
            candidate.redrob_signals.github_activity_score
        )

        features["recruiter_response_rate"] = (
            candidate.redrob_signals.recruiter_response_rate
        )

        features["connection_count"] = (
            candidate.redrob_signals.connection_count
        )

        features["endorsements_received"] = (
            candidate.redrob_signals.endorsements_received
        )

        features.update(
            self.skill.generate(candidate, job)
        )

        features.update(
            self.experience.generate(candidate, job)
        )

        features.update(
            self.behaviour.generate(candidate)
        )

        features.update(
            self.education.generate(candidate, job)
        )

        features.update(
            self.career.generate(candidate, job)
        )

        features.update(
            self.semantic.generate(candidate)
        )

        return features