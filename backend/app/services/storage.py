from typing import Dict, List, Optional
from loguru import logger
from app.schemas import Candidate, CandidateResponse


class InMemoryStorage:
    """In-memory storage for candidates and rankings."""
    
    def __init__(self):
        self.candidates: Dict[str, Candidate] = {}
        self.rankings: Dict[str, List[Dict]] = {}  # job_id -> list of ranked candidates
    
    def store_candidate(self, candidate: Candidate) -> None:
        """Store a candidate in memory."""
        self.candidates[candidate.candidate_id] = candidate
        logger.info(f"Stored candidate {candidate.candidate_id}")
    
    def get_candidate(self, candidate_id: str) -> Optional[Candidate]:
        """Get a candidate by ID."""
        return self.candidates.get(candidate_id)
    
    def store_ranking(self, job_id: str, ranked_candidates: List[Dict]) -> None:
        """Store ranking results for a job."""
        self.rankings[job_id] = ranked_candidates
        logger.info(f"Stored ranking for job {job_id} with {len(ranked_candidates)} candidates")
    
    def get_ranking(self, job_id: str) -> Optional[List[Dict]]:
        """Get ranking results for a job."""
        return self.rankings.get(job_id)
    
    def get_all_candidates(self) -> List[Candidate]:
        """Get all candidates."""
        return list(self.candidates.values())


# Global storage instance
storage = InMemoryStorage()
