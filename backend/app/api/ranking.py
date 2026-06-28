from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from loguru import logger

from app.schemas import RankingRequest, RankingResponse
from app.services.ranking_service import RankingService
from app.services.storage import storage
from app.dependencies import verify_recruiter

router = APIRouter(prefix="/rank", tags=["Ranking"])
ranking_service = RankingService()


@router.post("/", response_model=RankingResponse)
async def rank_candidates(
    request: RankingRequest,
    current_user: dict = Depends(verify_recruiter)
):
    """
    Rank candidates for a given job description.
    
    Args:
        request: RankingRequest with job description and candidates
        current_user: Current authenticated user
        
    Returns:
        RankingResponse with ranked candidates
    """
    try:
        logger.info(f"Ranking request from user {current_user.get('user_id')}")
        result = await ranking_service.rank_candidates(request)
        
        # Store ranking results
        job_id = f"job_{hash(request.job_description)}"
        ranking_data = [
            {
                "candidate_id": r.candidate_id,
                "prediction_score": r.prediction_score,
                "predicted_label": r.predicted_label,
                "ranking": r.ranking,
                "features": r.features
            }
            for r in result.ranked_candidates
        ]
        storage.store_ranking(job_id, ranking_data)
        
        return result
    except Exception as e:
        logger.error(f"Ranking endpoint error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.post("/batch", response_model=RankingResponse)
async def rank_candidates_batch(
    job_description: str,
    current_user: dict = Depends(verify_recruiter)
):
    """
    Rank all stored candidates for a given job description.
    
    Args:
        job_description: Job description text
        current_user: Current authenticated user
        
    Returns:
        RankingResponse with ranked candidates
    """
    try:
        logger.info(f"Batch ranking request from user {current_user.get('user_id')}")
        
        # Get all candidates from storage
        candidates = storage.get_all_candidates()
        
        if not candidates:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No candidates found. Please upload candidates first."
            )
        
        # Convert candidates to the format expected by RankingRequest
        candidates_data = []
        for candidate in candidates:
            candidate_dict = {
                "candidate_id": candidate.candidate_id,
                "profile": {
                    "headline": candidate.headline,
                    "summary": candidate.summary,
                    "years_of_experience": candidate.years_of_experience,
                    "current_title": candidate.current_title,
                    "current_company": candidate.current_company,
                    "current_industry": candidate.current_industry
                },
                "skills": [
                    {
                        "name": skill.name,
                        "proficiency": skill.proficiency,
                        "endorsements": skill.endorsements,
                        "duration_months": skill.duration_months
                    }
                    for skill in candidate.skills
                ],
                "education": [
                    {
                        "institution": edu.institution,
                        "degree": edu.degree,
                        "field_of_study": edu.field_of_study,
                        "start_year": edu.start_year,
                        "end_year": edu.end_year,
                        "grade": edu.grade,
                        "tier": edu.tier
                    }
                    for edu in candidate.education
                ],
                "career_history": [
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
                    for career in candidate.career_history
                ],
                "certifications": [
                    {
                        "name": cert.name,
                        "issuer": cert.issuer,
                        "issue_date": cert.issue_date,
                        "expiry_date": cert.expiry_date,
                        "credential_id": cert.credential_id
                    }
                    for cert in candidate.certifications
                ],
                "languages": [
                    {
                        "language": lang.language,
                        "proficiency": lang.proficiency
                    }
                    for lang in candidate.languages
                ],
                "redrob_signals": {
                    "profile_completeness_score": candidate.redrob_signals.profile_completeness_score if candidate.redrob_signals else 0.0,
                    "signup_date": candidate.redrob_signals.signup_date if candidate.redrob_signals else "",
                    "last_active_date": candidate.redrob_signals.last_active_date if candidate.redrob_signals else "",
                    "open_to_work_flag": candidate.redrob_signals.open_to_work_flag if candidate.redrob_signals else False,
                    "profile_views_received_30d": candidate.redrob_signals.profile_views_received_30d if candidate.redrob_signals else 0,
                    "applications_submitted_30d": candidate.redrob_signals.applications_submitted_30d if candidate.redrob_signals else 0,
                    "recruiter_response_rate": candidate.redrob_signals.recruiter_response_rate if candidate.redrob_signals else 0.0,
                    "avg_response_time_hours": candidate.redrob_signals.avg_response_time_hours if candidate.redrob_signals else 0.0,
                    "skill_assessment_scores": candidate.redrob_signals.skill_assessment_scores if candidate.redrob_signals else {},
                    "connection_count": candidate.redrob_signals.connection_count if candidate.redrob_signals else 0,
                    "endorsements_received": candidate.redrob_signals.endorsements_received if candidate.redrob_signals else 0,
                    "notice_period_days": candidate.redrob_signals.notice_period_days if candidate.redrob_signals else 0,
                    "expected_salary_range_inr_lpa": {
                        "min": candidate.redrob_signals.expected_salary_range_inr_lpa.min if candidate.redrob_signals else 0.0,
                        "max": candidate.redrob_signals.expected_salary_range_inr_lpa.max if candidate.redrob_signals else 0.0
                    },
                    "preferred_work_mode": candidate.redrob_signals.preferred_work_mode if candidate.redrob_signals else "",
                    "willing_to_relocate": candidate.redrob_signals.willing_to_relocate if candidate.redrob_signals else False,
                    "github_activity_score": candidate.redrob_signals.github_activity_score if candidate.redrob_signals else 0.0,
                    "search_appearance_30d": candidate.redrob_signals.search_appearance_30d if candidate.redrob_signals else 0,
                    "saved_by_recruiters_30d": candidate.redrob_signals.saved_by_recruiters_30d if candidate.redrob_signals else 0,
                    "interview_completion_rate": candidate.redrob_signals.interview_completion_rate if candidate.redrob_signals else 0.0,
                    "offer_acceptance_rate": candidate.redrob_signals.offer_acceptance_rate if candidate.redrob_signals else 0.0,
                    "verified_email": candidate.redrob_signals.verified_email if candidate.redrob_signals else False,
                    "verified_phone": candidate.redrob_signals.verified_phone if candidate.redrob_signals else False,
                    "linkedin_connected": candidate.redrob_signals.linkedin_connected if candidate.redrob_signals else False
                } if candidate.redrob_signals else {}
            }
            candidates_data.append(candidate_dict)
        
        # Create ranking request
        ranking_request = RankingRequest(
            job_description=job_description,
            candidates=candidates_data
        )
        
        # Rank candidates
        result = await ranking_service.rank_candidates(ranking_request)
        
        # Store ranking results
        job_id = f"job_{hash(job_description)}"
        ranking_data = [
            {
                "candidate_id": r.candidate_id,
                "prediction_score": r.prediction_score,
                "predicted_label": r.predicted_label,
                "ranking": r.ranking,
                "features": r.features
            }
            for r in result.ranked_candidates
        ]
        storage.store_ranking(job_id, ranking_data)
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Batch ranking endpoint error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
