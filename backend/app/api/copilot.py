from fastapi import APIRouter, Depends
from typing import Dict, Any, List
from pydantic import BaseModel
from loguru import logger

from app.dependencies import verify_recruiter
from app.services.storage import storage

router = APIRouter(prefix="/copilot", tags=["Copilot"])


class CopilotRequest(BaseModel):
    """Schema for recruiter copilot requests."""
    question: str
    candidate_ids: List[str] = []
    context: Dict[str, Any] = {}


@router.post("/")
async def recruiter_copilot(
    request: CopilotRequest,
    current_user: dict = Depends(verify_recruiter)
) -> Dict[str, Any]:
    """
    Recruiter copilot for answering questions about candidates.
    
    Args:
        request: CopilotRequest with question and context
        current_user: Current authenticated user
        
    Returns:
        Dictionary with answer and supporting data
    """
    try:
        logger.info(f"Copilot request from user {current_user.get('user_id')}: {request.question}")
        
        # Get candidates from storage
        candidates = []
        if request.candidate_ids:
            for candidate_id in request.candidate_ids:
                candidate = storage.get_candidate(candidate_id)
                if candidate:
                    candidates.append(candidate)
        else:
            # If no specific candidates, get all candidates
            candidates = storage.get_all_candidates()
        
        # Analyze the question and generate response based on structured data
        question_lower = request.question.lower()
        answer = ""
        supporting_data = {}
        confidence = 0.8
        
        # Handle different types of questions
        if "why is candidate" in question_lower and "ranked above" in question_lower:
            # Comparison question
            if len(candidates) >= 2:
                answer = self._compare_candidates(candidates[0], candidates[1])
                supporting_data = {
                    "candidate_1": {
                        "id": candidates[0].candidate_id,
                        "skills": [s.name for s in candidates[0].skills],
                        "experience": candidates[0].years_of_experience
                    },
                    "candidate_2": {
                        "id": candidates[1].candidate_id,
                        "skills": [s.name for s in candidates[1].skills],
                        "experience": candidates[1].years_of_experience
                    }
                }
            else:
                answer = "I need at least 2 candidates to compare them."
                confidence = 0.3
        
        elif "missing skills" in question_lower:
            # Missing skills question
            if candidates:
                missing_skills = self._get_missing_skills(candidates[0], request.context.get("job_description", ""))
                answer = f"Candidate {candidates[0].candidate_id} is missing the following skills: {', '.join(missing_skills)}"
                supporting_data = {"missing_skills": missing_skills}
            else:
                answer = "Please specify a candidate to analyze missing skills."
                confidence = 0.3
        
        elif "career fit" in question_lower:
            # Career fit question
            if candidates:
                answer = self._analyze_career_fit(candidates[0])
                supporting_data = {
                    "career_history": [
                        {
                            "title": career.title,
                            "company": career.company,
                            "duration_months": career.duration_months
                        }
                        for career in candidates[0].career_history
                    ]
                }
            else:
                answer = "Please specify a candidate to analyze career fit."
                confidence = 0.3
        
        elif "top skills" in question_lower:
            # Top skills question
            all_skills = []
            for candidate in candidates:
                for skill in candidate.skills:
                    all_skills.append(skill.name)
            
            from collections import Counter
            skill_counter = Counter(all_skills)
            top_skills = skill_counter.most_common(5)
            
            answer = f"The most common skills across candidates are: {', '.join([s[0] for s in top_skills])}"
            supporting_data = {"top_skills": [{"skill": s[0], "count": s[1]} for s in top_skills]}
        
        else:
            # General question
            answer = f"I analyzed {len(candidates)} candidate(s). Based on the available data, I can help you compare candidates, identify missing skills, or analyze career fit. Please ask a more specific question."
            confidence = 0.5
        
        return {
            "answer": answer,
            "supporting_data": supporting_data,
            "confidence": confidence,
            "candidates_analyzed": len(candidates)
        }
        
    except Exception as e:
        logger.error(f"Copilot endpoint error: {str(e)}")
        raise
    
    def _compare_candidates(self, candidate1, candidate2) -> str:
        """Compare two candidates and explain why one might be ranked higher."""
        skills1 = {s.name.lower() for s in candidate1.skills}
        skills2 = {s.name.lower() for s in candidate2.skills}
        
        exp1 = candidate1.years_of_experience
        exp2 = candidate2.years_of_experience
        
        reasons = []
        
        if exp1 > exp2:
            reasons.append(f"Candidate {candidate1.candidate_id} has more experience ({exp1} vs {exp2} years)")
        elif exp2 > exp1:
            reasons.append(f"Candidate {candidate2.candidate_id} has more experience ({exp2} vs {exp1} years)")
        
        skill_overlap = len(skills1 & skills2)
        if skill_overlap > 0:
            reasons.append(f"Both candidates share {skill_overlap} skills")
        
        if len(skills1) > len(skills2):
            reasons.append(f"Candidate {candidate1.candidate_id} has more skills ({len(skills1)} vs {len(skills2)})")
        
        if not reasons:
            return f"Candidates {candidate1.candidate_id} and {candidate2.candidate_id} have similar profiles."
        
        return ". ".join(reasons) + "."
    
    def _get_missing_skills(self, candidate, job_description: str) -> List[str]:
        """Get missing skills for a candidate based on job description."""
        # Simple keyword matching for missing skills
        required_skills = ["python", "machine learning", "sql", "aws", "docker", "kubernetes"]
        candidate_skills = {s.name.lower() for s in candidate.skills}
        
        missing = [skill for skill in required_skills if skill not in candidate_skills]
        return missing
    
    def _analyze_career_fit(self, candidate) -> str:
        """Analyze career fit for a candidate."""
        if not candidate.career_history:
            return f"Candidate {candidate.candidate_id} has no career history available."
        
        total_experience = sum(c.duration_months for c in candidate.career_history if c.duration_months)
        avg_tenure = total_experience / len(candidate.career_history) if candidate.career_history else 0
        
        current_role = candidate.career_history[0].title if candidate.career_history else "Unknown"
        
        return f"Candidate {candidate.candidate_id} has {len(candidate.career_history)} career entries with an average tenure of {avg_tenure:.1f} months. Current role: {current_role}."
