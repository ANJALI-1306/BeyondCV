from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
from loguru import logger

from app.schemas import ExplanationResponse
from app.services.explanation_service import ExplanationService
from app.services.storage import storage
from app.dependencies import verify_recruiter

router = APIRouter(prefix="/explain", tags=["Explainability"])
explanation_service = ExplanationService()


@router.get("/candidate/{candidate_id}", response_model=ExplanationResponse)
async def explain_candidate(
    candidate_id: str,
    prediction_score: float,
    ranking: Optional[int] = None,
    current_user: dict = Depends(verify_recruiter)
):
    """
    Get SHAP explanation for a candidate's ranking.
    
    Args:
        candidate_id: ID of the candidate
        prediction_score: Prediction score for the candidate
        ranking: Optional ranking position
        current_user: Current authenticated user
        
    Returns:
        ExplanationResponse with SHAP values and textual explanation
    """
    try:
        logger.info(f"Explanation request for candidate {candidate_id} by user {current_user.get('user_id')}")
        
        # Get candidate from storage to extract features
        candidate = storage.get_candidate(candidate_id)
        candidate_features = None
        
        if candidate:
            # Extract basic features for explanation
            candidate_features = {
                "years_of_experience": candidate.years_of_experience,
                "num_skills": len(candidate.skills),
                "current_title": candidate.current_title,
                "current_company": candidate.current_company
            }
        
        explanation = await explanation_service.explain_candidate(
            candidate_id=candidate_id,
            prediction_score=prediction_score,
            ranking=ranking,
            candidate_features=candidate_features
        )
        return explanation
    except Exception as e:
        logger.error(f"Explanation endpoint error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
