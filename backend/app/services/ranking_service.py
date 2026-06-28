from typing import List, Dict, Any
from pathlib import Path
import sys
import pandas as pd
from loguru import logger

# Add ml folder to Python path
project_root = Path(__file__).resolve().parents[3]
ml_path = project_root / "ml"

if str(ml_path) not in sys.path:
    sys.path.insert(0, str(ml_path))

from app.services.ml_service import ml_service
from app.schemas import RankingRequest, RankingResult, RankingResponse
from app.exceptions import PredictionError
from datetime import datetime

from src.preprocessing.candidate_parser import CandidateParser
from src.preprocessing.job_parser import JobParser
from src.features.feature_generator import FeatureGenerator


class RankingService:
    """Service for ranking candidates based on job descriptions."""

    def __init__(self):
        self.ml_service = ml_service
        self.candidate_parser = CandidateParser()
        self.job_parser = JobParser()
        self.feature_generator = FeatureGenerator()

    async def rank_candidates(self, request: RankingRequest) -> RankingResponse:
        try:
            logger.info(f"Ranking {len(request.candidates)} candidates")

            job = self.job_parser.parse(request.job_description)

            ml_candidates = []
            for candidate_data in request.candidates:
                ml_candidate = self.candidate_parser.parse(candidate_data)
                ml_candidates.append(ml_candidate)

            features_list = []
            for ml_candidate in ml_candidates:
                features = self.feature_generator.generate(ml_candidate, job)
                features["candidate_id"] = ml_candidate.candidate_id
                features_list.append(features)

            features_df = pd.DataFrame(features_list)

            prediction_scores, predicted_labels = self.ml_service.predict(features_df)

            ranked_candidates = []
            for idx, ml_candidate in enumerate(ml_candidates):
                result = RankingResult(
                    candidate_id=ml_candidate.candidate_id,
                    prediction_score=float(prediction_scores[idx]),
                    predicted_label=int(predicted_labels[idx]),
                    ranking=0,
                    features=features_df.iloc[idx].to_dict()
                )
                ranked_candidates.append(result)

            ranked_candidates.sort(
                key=lambda x: x.prediction_score,
                reverse=True
            )

            for rank, candidate in enumerate(ranked_candidates, start=1):
                candidate.ranking = rank

            average_score = (
                sum(c.prediction_score for c in ranked_candidates) /
                len(ranked_candidates)
                if ranked_candidates else 0.0
            )

            response = RankingResponse(
                job_description=request.job_description,
                total_candidates=len(ranked_candidates),
                ranked_candidates=ranked_candidates,
                average_score=average_score,
                generated_at=datetime.utcnow()
            )

            logger.info(
                f"Ranking completed for {len(ranked_candidates)} candidates"
            )

            return response

        except Exception as e:
            logger.error(f"Ranking failed: {str(e)}")
            raise PredictionError(
                message="Failed to rank candidates",
                details={"error": str(e)}
            )