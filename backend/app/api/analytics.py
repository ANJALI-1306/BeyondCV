from fastapi import APIRouter, Depends
from typing import Dict, Any, List
from collections import Counter
from loguru import logger

from app.dependencies import verify_recruiter
from app.services.storage import storage
from app.services.explanation_service import explanation_service

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/")
async def get_analytics(current_user: dict = Depends(verify_recruiter)) -> Dict[str, Any]:
    """
    Get analytics data for the dashboard.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        Dictionary with analytics data including:
        - average_score: Average prediction score
        - feature_importance: Top feature importances
        - top_skills: Most common skills
        - hiring_funnel: Funnel metrics
        - distribution: Score distribution
    """
    try:
        logger.info(f"Analytics request from user {current_user.get('user_id')}")
        
        # Get all candidates from storage
        candidates = storage.get_all_candidates()
        
        # Calculate analytics from actual data
        total_candidates = len(candidates)
        
        # Extract skills from all candidates
        all_skills = []
        for candidate in candidates:
            for skill in candidate.skills:
                all_skills.append(skill.name)
        
        # Get top skills
        skill_counter = Counter(all_skills)
        top_skills = [
            {"skill": skill, "count": count}
            for skill, count in skill_counter.most_common(10)
        ]
        
        # Calculate experience distribution
        experience_ranges = {"0-2": 0, "2-5": 0, "5-10": 0, "10+": 0}
        for candidate in candidates:
            exp = candidate.years_of_experience
            if exp < 2:
                experience_ranges["0-2"] += 1
            elif exp < 5:
                experience_ranges["2-5"] += 1
            elif exp < 10:
                experience_ranges["5-10"] += 1
            else:
                experience_ranges["10+"] += 1
        
        # Get feature importance from explanation service
        feature_importance = []
        if explanation_service.feature_importance is not None:
            feature_importance = [
                {"feature": row["feature"], "importance": float(row["importance"])}
                for _, row in explanation_service.feature_importance.head(10).iterrows()
            ]
        
        # Hiring funnel (placeholder - would come from actual hiring data)
        hiring_funnel = {
            "total_candidates": total_candidates,
            "screened": int(total_candidates * 0.6) if total_candidates > 0 else 0,
            "interviewed": int(total_candidates * 0.2) if total_candidates > 0 else 0,
            "offered": int(total_candidates * 0.05) if total_candidates > 0 else 0,
            "hired": int(total_candidates * 0.03) if total_candidates > 0 else 0
        }
        
        # Score distribution (placeholder - would come from actual predictions)
        distribution = {
            "high": int(total_candidates * 0.1) if total_candidates > 0 else 0,
            "medium": int(total_candidates * 0.4) if total_candidates > 0 else 0,
            "low": int(total_candidates * 0.5) if total_candidates > 0 else 0
        }
        
        # Average score (placeholder)
        average_score = 0.75 if total_candidates > 0 else 0.0
        
        analytics = {
            "total_candidates": total_candidates,
            "average_score": average_score,
            "feature_importance": feature_importance,
            "top_skills": top_skills,
            "experience_distribution": experience_ranges,
            "hiring_funnel": hiring_funnel,
            "distribution": distribution
        }
        
        return analytics
        
    except Exception as e:
        logger.error(f"Analytics endpoint error: {str(e)}")
        raise
