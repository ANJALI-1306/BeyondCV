from typing import List, Optional, Dict, Any
from pathlib import Path
import sys
from loguru import logger

# Add ml/src to path to import ML modules
ml_src_path = Path(__file__).parent.parent.parent.parent / "ml" / "src"
if str(ml_src_path) not in sys.path:
    sys.path.insert(0, str(ml_src_path))

from app.schemas import Candidate, CandidateCreate, CandidateResponse
from app.config import settings
from app.exceptions import ParsingError, FileUploadError

# Import ML modules
from src.preprocessing.candidate_parser import CandidateParser
from src.preprocessing.job_parser import JobParser
from src.preprocessing.candidate_builder import CandidateBuilder

class CandidateService:
    """Service for parsing and managing candidate data."""
    
    def __init__(self):
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(exist_ok=True)
        self.candidate_parser = CandidateParser()
        self.job_parser = JobParser()
        self.candidate_builder = CandidateBuilder()
    
    async def parse_resume(self, file_path: str) -> Candidate:
        """
        Parse a resume file and return candidate data.
        
        Args:
            file_path: Path to the resume file
            
        Returns:
            Candidate object with parsed data
        """
        try:
            logger.info(f"Parsing resume from {file_path}")
            
            # For now, we'll assume the resume is already parsed to JSON
            # In a real implementation, you would use a resume parser here
            # This could be PyResParser, ResumeParser, or similar
            
            # Placeholder - in production, integrate with a resume parser
            candidate_data = self.candidate_builder.build(file_path)
            
            # Use the ML CandidateParser
            ml_candidate = self.candidate_parser.parse(candidate_data)
            
            # Convert ML candidate to API schema
            candidate = Candidate(
                candidate_id=ml_candidate.candidate_id,
                headline=ml_candidate.headline,
                summary=ml_candidate.summary,
                years_of_experience=ml_candidate.years_of_experience,
                current_title=ml_candidate.current_title,
                current_company=ml_candidate.current_company,
                current_industry=ml_candidate.current_industry,
                skills=[
                    {
                        "name": skill.name,
                        "proficiency": skill.proficiency,
                        "endorsements": skill.endorsements,
                        "duration_months": skill.duration_months
                    }
                    for skill in ml_candidate.skills
                ],
                education=[
                    {
                        "institution": edu.institution,
                        "degree": edu.degree,
                        "field_of_study": edu.field_of_study,
                        "start_year": edu.start_year,
                        "end_year": edu.end_year,
                        "grade": edu.grade,
                        "tier": edu.tier
                    }
                    for edu in ml_candidate.education
                ],
                career_history=[
                    {
                        "company": career.company,
                        "title": career.title,
                        "start_date": career.start_date,
                        "end_date": career.end_date,
                        "duration_months": career.duration_months,
                        "is_current": career.is_current,
                        "industry": career.industry,
                        "company_size": career.company_size,
                        "description": career.description
                    }
                    for career in ml_candidate.career_history
                ],
                certifications=[
                    {
                        "name": cert.name,
                        "issuer": cert.issuer,
                        "issue_date": cert.issue_date,
                        "expiry_date": cert.expiry_date,
                        "credential_id": cert.credential_id
                    }
                    for cert in ml_candidate.certifications
                ],
                languages=[
                    {
                        "language": lang.language,
                        "proficiency": lang.proficiency
                    }
                    for lang in ml_candidate.languages
                ],
                redrob_signals={
                    "profile_completeness_score": ml_candidate.redrob_signals.profile_completeness_score if ml_candidate.redrob_signals else 0.0,
                    "signup_date": ml_candidate.redrob_signals.signup_date if ml_candidate.redrob_signals else "",
                    "last_active_date": ml_candidate.redrob_signals.last_active_date if ml_candidate.redrob_signals else "",
                    "open_to_work_flag": ml_candidate.redrob_signals.open_to_work_flag if ml_candidate.redrob_signals else False,
                    "profile_views_received_30d": ml_candidate.redrob_signals.profile_views_received_30d if ml_candidate.redrob_signals else 0,
                    "applications_submitted_30d": ml_candidate.redrob_signals.applications_submitted_30d if ml_candidate.redrob_signals else 0,
                    "recruiter_response_rate": ml_candidate.redrob_signals.recruiter_response_rate if ml_candidate.redrob_signals else 0.0,
                    "avg_response_time_hours": ml_candidate.redrob_signals.avg_response_time_hours if ml_candidate.redrob_signals else 0.0,
                    "skill_assessment_scores": ml_candidate.redrob_signals.skill_assessment_scores if ml_candidate.redrob_signals else {},
                    "connection_count": ml_candidate.redrob_signals.connection_count if ml_candidate.redrob_signals else 0,
                    "endorsements_received": ml_candidate.redrob_signals.endorsements_received if ml_candidate.redrob_signals else 0,
                    "notice_period_days": ml_candidate.redrob_signals.notice_period_days if ml_candidate.redrob_signals else 0,
                    "expected_salary_range_inr_lpa": {
                        "min": ml_candidate.redrob_signals.expected_salary_range_inr_lpa.min if ml_candidate.redrob_signals else 0.0,
                        "max": ml_candidate.redrob_signals.expected_salary_range_inr_lpa.max if ml_candidate.redrob_signals else 0.0
                    },
                    "preferred_work_mode": ml_candidate.redrob_signals.preferred_work_mode if ml_candidate.redrob_signals else "",
                    "willing_to_relocate": ml_candidate.redrob_signals.willing_to_relocate if ml_candidate.redrob_signals else False,
                    "github_activity_score": ml_candidate.redrob_signals.github_activity_score if ml_candidate.redrob_signals else 0.0,
                    "search_appearance_30d": ml_candidate.redrob_signals.search_appearance_30d if ml_candidate.redrob_signals else 0,
                    "saved_by_recruiters_30d": ml_candidate.redrob_signals.saved_by_recruiters_30d if ml_candidate.redrob_signals else 0,
                    "interview_completion_rate": ml_candidate.redrob_signals.interview_completion_rate if ml_candidate.redrob_signals else 0.0,
                    "offer_acceptance_rate": ml_candidate.redrob_signals.offer_acceptance_rate if ml_candidate.redrob_signals else 0.0,
                    "verified_email": ml_candidate.redrob_signals.verified_email if ml_candidate.redrob_signals else False,
                    "verified_phone": ml_candidate.redrob_signals.verified_phone if ml_candidate.redrob_signals else False,
                    "linkedin_connected": ml_candidate.redrob_signals.linkedin_connected if ml_candidate.redrob_signals else False
                } if ml_candidate.redrob_signals else {}
            )
            
            logger.info(f"Resume parsed successfully for candidate {candidate.candidate_id}")
            return candidate
            
        except Exception as e:
            logger.error(f"Resume parsing failed: {str(e)}")
            raise ParsingError(
                message="Failed to parse resume",
                details={"error": str(e), "file_path": file_path}
            )
    
    async def create_candidate(self, candidate_data: CandidateCreate) -> Candidate:
        """
        Create a candidate from JSON data.
        
        Args:
            candidate_data: CandidateCreate schema with candidate data
            
        Returns:
            Candidate object
        """
        try:
            logger.info(f"Creating candidate from JSON data")
            
            # Convert CandidateCreate to the format expected by ML CandidateParser
            candidate_dict = {
                "candidate_id": candidate_data.profile.get("candidate_id", f"candidate_{hash(str(candidate_data))}"),
                "profile": candidate_data.profile,
                "skills": candidate_data.skills,
                "education": candidate_data.education,
                "career_history": candidate_data.career_history,
                "certifications": candidate_data.certifications,
                "languages": candidate_data.languages,
                "redrob_signals": candidate_data.redrob_signals
            }
            
            # Use the ML CandidateParser
            ml_candidate = self.candidate_parser.parse(candidate_dict)
            
            # Convert ML candidate to API schema
            candidate = Candidate(
                candidate_id=ml_candidate.candidate_id,
                headline=ml_candidate.headline,
                summary=ml_candidate.summary,
                years_of_experience=ml_candidate.years_of_experience,
                current_title=ml_candidate.current_title,
                current_company=ml_candidate.current_company,
                current_industry=ml_candidate.current_industry,
                skills=[
                    {
                        "name": skill.name,
                        "proficiency": skill.proficiency,
                        "endorsements": skill.endorsements,
                        "duration_months": skill.duration_months
                    }
                    for skill in ml_candidate.skills
                ],
                education=[
                    {
                        "institution": edu.institution,
                        "degree": edu.degree,
                        "field_of_study": edu.field_of_study,
                        "start_year": edu.start_year,
                        "end_year": edu.end_year,
                        "grade": edu.grade,
                        "tier": edu.tier
                    }
                    for edu in ml_candidate.education
                ],
                career_history=[
                    {
                        "company": career.company,
                        "title": career.title,
                        "start_date": career.start_date,
                        "end_date": career.end_date,
                        "duration_months": career.duration_months,
                        "is_current": career.is_current,
                        "industry": career.industry,
                        "company_size": career.company_size,
                        "description": career.description
                    }
                    for career in ml_candidate.career_history
                ],
                certifications=[
                    {
                        "name": cert.name,
                        "issuer": cert.issuer,
                        "issue_date": cert.issue_date,
                        "expiry_date": cert.expiry_date,
                        "credential_id": cert.credential_id
                    }
                    for cert in ml_candidate.certifications
                ],
                languages=[
                    {
                        "language": lang.language,
                        "proficiency": lang.proficiency
                    }
                    for lang in ml_candidate.languages
                ],
                redrob_signals={
                    "profile_completeness_score": ml_candidate.redrob_signals.profile_completeness_score if ml_candidate.redrob_signals else 0.0,
                    "signup_date": ml_candidate.redrob_signals.signup_date if ml_candidate.redrob_signals else "",
                    "last_active_date": ml_candidate.redrob_signals.last_active_date if ml_candidate.redrob_signals else "",
                    "open_to_work_flag": ml_candidate.redrob_signals.open_to_work_flag if ml_candidate.redrob_signals else False,
                    "profile_views_received_30d": ml_candidate.redrob_signals.profile_views_received_30d if ml_candidate.redrob_signals else 0,
                    "applications_submitted_30d": ml_candidate.redrob_signals.applications_submitted_30d if ml_candidate.redrob_signals else 0,
                    "recruiter_response_rate": ml_candidate.redrob_signals.recruiter_response_rate if ml_candidate.redrob_signals else 0.0,
                    "avg_response_time_hours": ml_candidate.redrob_signals.avg_response_time_hours if ml_candidate.redrob_signals else 0.0,
                    "skill_assessment_scores": ml_candidate.redrob_signals.skill_assessment_scores if ml_candidate.redrob_signals else {},
                    "connection_count": ml_candidate.redrob_signals.connection_count if ml_candidate.redrob_signals else 0,
                    "endorsements_received": ml_candidate.redrob_signals.endorsements_received if ml_candidate.redrob_signals else 0,
                    "notice_period_days": ml_candidate.redrob_signals.notice_period_days if ml_candidate.redrob_signals else 0,
                    "expected_salary_range_inr_lpa": {
                        "min": ml_candidate.redrob_signals.expected_salary_range_inr_lpa.min if ml_candidate.redrob_signals else 0.0,
                        "max": ml_candidate.redrob_signals.expected_salary_range_inr_lpa.max if ml_candidate.redrob_signals else 0.0
                    },
                    "preferred_work_mode": ml_candidate.redrob_signals.preferred_work_mode if ml_candidate.redrob_signals else "",
                    "willing_to_relocate": ml_candidate.redrob_signals.willing_to_relocate if ml_candidate.redrob_signals else False,
                    "github_activity_score": ml_candidate.redrob_signals.github_activity_score if ml_candidate.redrob_signals else 0.0,
                    "search_appearance_30d": ml_candidate.redrob_signals.search_appearance_30d if ml_candidate.redrob_signals else 0,
                    "saved_by_recruiters_30d": ml_candidate.redrob_signals.saved_by_recruiters_30d if ml_candidate.redrob_signals else 0,
                    "interview_completion_rate": ml_candidate.redrob_signals.interview_completion_rate if ml_candidate.redrob_signals else 0.0,
                    "offer_acceptance_rate": ml_candidate.redrob_signals.offer_acceptance_rate if ml_candidate.redrob_signals else 0.0,
                    "verified_email": ml_candidate.redrob_signals.verified_email if ml_candidate.redrob_signals else False,
                    "verified_phone": ml_candidate.redrob_signals.verified_phone if ml_candidate.redrob_signals else False,
                    "linkedin_connected": ml_candidate.redrob_signals.linkedin_connected if ml_candidate.redrob_signals else False
                } if ml_candidate.redrob_signals else {}
            )
            
            logger.info(f"Candidate created: {candidate.candidate_id}")
            return candidate
            
        except Exception as e:
            logger.error(f"Candidate creation failed: {str(e)}")
            raise ParsingError(
                message="Failed to create candidate",
                details={"error": str(e)}
            )
    
    async def get_candidate(self, candidate_id: str) -> CandidateResponse:
        """
        Get a candidate by ID.
        
        Args:
            candidate_id: ID of the candidate
            
        Returns:
            CandidateResponse with candidate data
        """
        try:
            logger.info(f"Fetching candidate {candidate_id}")
            
            # This will be implemented with actual data storage in Phase 2
            # For now, return a placeholder
            candidate = CandidateResponse(
                candidate_id=candidate_id,
                headline="Software Engineer",
                summary="Experienced software engineer",
                years_of_experience=5.0,
                current_title="Senior Software Engineer",
                current_company="Tech Corp",
                skills=[],
                education=[],
                career_history=[]
            )
            
            return candidate
            
        except Exception as e:
            logger.error(f"Failed to fetch candidate: {str(e)}")
            raise
