from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict
from datetime import datetime


class RankingRequest(BaseModel):
    """Schema for ranking request."""
    job_description: str
    candidates: List[dict] = Field(default_factory=list)


class RankingResult(BaseModel):
    """Schema for individual ranking result."""
    candidate_id: str
    prediction_score: float
    predicted_label: int
    ranking: int
    features: Dict[str, Any] = Field(default_factory=dict)


class RankingResponse(BaseModel):
    """Schema for ranking response."""
    job_description: str
    total_candidates: int
    ranked_candidates: List[RankingResult]
    average_score: float
    generated_at: datetime = Field(default_factory=datetime.utcnow)


class FeatureImportance(BaseModel):
    feature: str
    importance: float


class SHAPValue(BaseModel):
    feature: str
    value: float
    base_value: float


class ExplanationResponse(BaseModel):
    """Schema for candidate explanation response."""
    candidate_id: str
    prediction_score: float
    ranking: Optional[int] = None
    top_features: List[FeatureImportance]
    negative_features: List[FeatureImportance]
    shap_values: List[SHAPValue]
    waterfall_image_path: Optional[str] = None
    textual_explanation: str
