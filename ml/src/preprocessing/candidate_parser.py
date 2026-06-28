from src.preprocessing.candidate import (
    Candidate,
    CareerEntry,
    Certification,
    Education,
    Language,
    RedrobSignals,
    SalaryRange,
    Skill,
)


class CandidateParser:

    @staticmethod
    def parse(candidate_json):

        profile = candidate_json.get("profile", {})

        skills = [
            Skill(
                name=skill.get("name", ""),
                proficiency=skill.get("proficiency", ""),
                endorsements=skill.get("endorsements", 0),
                duration_months=skill.get("duration_months", 0),
            )
            for skill in candidate_json.get("skills", [])
        ]

        education = [
            Education(
                institution=edu.get("institution", ""),
                degree=edu.get("degree", ""),
                field_of_study=edu.get("field_of_study", ""),
                start_year=edu.get("start_year"),
                end_year=edu.get("end_year"),
                grade=edu.get("grade", ""),
                tier=edu.get("tier", ""),
            )
            for edu in candidate_json.get("education", [])
        ]

        career_history = [
            CareerEntry(
                company=career.get("company", ""),
                title=career.get("title", ""),
                start_date=career.get("start_date"),
                end_date=career.get("end_date"),
                duration_months=career.get("duration_months", 0),
                is_current=career.get("is_current", False),
                industry=career.get("industry", ""),
                company_size=career.get("company_size", ""),
                description=career.get("description", ""),
            )
            for career in candidate_json.get("career_history", [])
        ]

        certifications = [
            Certification(
                name=cert.get("name", ""),
                issuer=cert.get("issuer", ""),
                issue_date=cert.get("issue_date"),
                expiry_date=cert.get("expiry_date"),
                credential_id=cert.get("credential_id", ""),
            )
            for cert in candidate_json.get("certifications", [])
        ]

        languages = [
            Language(
                language=language.get("language", ""),
                proficiency=language.get("proficiency", ""),
            )
            for language in candidate_json.get("languages", [])
        ]

        signals = candidate_json.get("redrob_signals", {})
        salary = signals.get("expected_salary_range_inr_lpa", {})

        redrob_signals = RedrobSignals(
            profile_completeness_score=signals.get("profile_completeness_score", 0.0),
            signup_date=signals.get("signup_date", ""),
            last_active_date=signals.get("last_active_date", ""),
            open_to_work_flag=signals.get("open_to_work_flag", False),
            profile_views_received_30d=signals.get("profile_views_received_30d", 0),
            applications_submitted_30d=signals.get("applications_submitted_30d", 0),
            recruiter_response_rate=signals.get("recruiter_response_rate", 0.0),
            avg_response_time_hours=signals.get("avg_response_time_hours", 0.0),
            skill_assessment_scores=signals.get("skill_assessment_scores", {}),
            connection_count=signals.get("connection_count", 0),
            endorsements_received=signals.get("endorsements_received", 0),
            notice_period_days=signals.get("notice_period_days", 0),
            expected_salary_range_inr_lpa=SalaryRange(
                min=salary.get("min", 0.0),
                max=salary.get("max", 0.0),
            ),
            preferred_work_mode=signals.get("preferred_work_mode", ""),
            willing_to_relocate=signals.get("willing_to_relocate", False),
            github_activity_score=signals.get("github_activity_score", 0.0),
            search_appearance_30d=signals.get("search_appearance_30d", 0),
            saved_by_recruiters_30d=signals.get("saved_by_recruiters_30d", 0),
            interview_completion_rate=signals.get("interview_completion_rate", 0.0),
            offer_acceptance_rate=signals.get("offer_acceptance_rate", 0.0),
            verified_email=signals.get("verified_email", False),
            verified_phone=signals.get("verified_phone", False),
            linkedin_connected=signals.get("linkedin_connected", False),
        )

        return Candidate(
            candidate_id=candidate_json.get("candidate_id", ""),

            name=profile.get("name", ""),
            email=profile.get("email", ""),
            phone=profile.get("phone", ""),
            location=profile.get("location", ""),
            linkedin_url=profile.get(
                "linkedin_url",
                profile.get("linkedin", "")
            ),
            github_url=profile.get(
                "github_url",
                profile.get("github", "")
            ),
            portfolio_url=profile.get("portfolio_url", ""),

            headline=profile.get("headline", ""),
            summary=profile.get("summary", ""),
            years_of_experience=profile.get("years_of_experience", 0.0),
            current_title=profile.get("current_title", ""),
            current_company=profile.get("current_company", ""),
            current_industry=profile.get("current_industry", ""),

            career_history=career_history,
            education=education,
            skills=skills,
            certifications=certifications,
            languages=languages,
            redrob_signals=redrob_signals,
        )git status