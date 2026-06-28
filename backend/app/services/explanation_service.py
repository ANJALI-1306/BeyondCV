from pathlib import Path
from typing import List, Dict, Any, Optional
import sys
import pickle
import pandas as pd
import numpy as np
from loguru import logger


ml_src_path = Path(__file__).parent.parent.parent.parent / "ml" / "src"
if str(ml_src_path) not in sys.path:
    sys.path.insert(0, str(ml_src_path))

from app.config import settings
from app.schemas import ExplanationResponse, FeatureImportance, SHAPValue
from app.exceptions import FileNotFoundError




class ExplanationService:
    """Service for generating SHAP explanations for candidate rankings."""
    
    def __init__(self):
        self.shap_values = None
        self.feature_importance = None
        self._load_shap_values()
    
    def _load_shap_values(self):
        """Load pre-computed SHAP values and feature importance."""
        try:
            shap_path = Path(settings.ML_SHAP_VALUES_PATH)
            if shap_path.exists():
                logger.info(f"Loading SHAP values from {shap_path}")
                with open(shap_path, "rb") as f:
                    self.shap_values = pickle.load(f)
                logger.info("SHAP values loaded successfully")
            else:
                logger.warning(f"SHAP values file not found at {shap_path}")
            
            # Load feature importance
            feature_importance_path = Path(settings.ML_OUTPUT_DIR) / "explainability" / "shap_feature_importance.csv"
            if feature_importance_path.exists():
                logger.info(f"Loading feature importance from {feature_importance_path}")
                self.feature_importance = pd.read_csv(feature_importance_path)
                logger.info("Feature importance loaded successfully")
            else:
                logger.warning(f"Feature importance file not found at {feature_importance_path}")
                
        except Exception as e:
            logger.error(f"Failed to load SHAP values: {str(e)}")
    
    async def explain_candidate(
        self,
        candidate_id: str,
        prediction_score: float,
        ranking: Optional[int] = None,
        candidate_features: Optional[Dict[str, Any]] = None
    ) -> ExplanationResponse:
        """
        Generate explanation for a candidate's ranking.
        
        Args:
            candidate_id: ID of the candidate
            prediction_score: Prediction score for the candidate
            ranking: Ranking position of the candidate
            candidate_features: Optional feature dictionary for the candidate
            
        Returns:
            ExplanationResponse with SHAP values and textual explanation
        """
        try:
            logger.info(f"Generating explanation for candidate {candidate_id}")
            
            # Generate top features from feature importance
            top_features = self._get_top_features(candidate_features)
            
            # Generate negative features
            negative_features = self._get_negative_features(candidate_features)
            
            # Generate SHAP values (placeholder - would need actual SHAP computation)
            shap_values = self._get_shap_values(candidate_id, candidate_features)
            
            # Waterfall image path
            waterfall_image_path = f"outputs/explainability/{candidate_id}_waterfall.png"
            
            # Generate textual explanation
            textual_explanation = self._generate_textual_explanation(
                candidate_id,
                prediction_score,
                top_features,
                negative_features
            )
            
            response = ExplanationResponse(
                candidate_id=candidate_id,
                prediction_score=prediction_score,
                ranking=ranking,
                top_features=top_features,
                negative_features=negative_features,
                shap_values=shap_values,
                waterfall_image_path=waterfall_image_path,
                textual_explanation=textual_explanation
            )
            
            logger.info(f"Explanation generated for candidate {candidate_id}")
            return response
            
        except Exception as e:
            logger.error(f"Explanation generation failed: {str(e)}")
            raise
    
    def _get_top_features(
        self,
        candidate_features: Optional[Dict[str, Any]]
    ) -> List[FeatureImportance]:
        """Get top positive features for the candidate."""
        if self.feature_importance is None:
            return [
                FeatureImportance(feature="skill_match", importance=0.85),
                FeatureImportance(feature="experience_match", importance=0.72),
            ]
        
        # Get top 5 features by importance
        top_features_df = self.feature_importance.head(5)
        
        top_features = [
            FeatureImportance(
                feature=row["feature"],
                importance=float(row["importance"])
            )
            for _, row in top_features_df.iterrows()
        ]
        
        return top_features
    
    def _get_negative_features(
        self,
        candidate_features: Optional[Dict[str, Any]]
    ) -> List[FeatureImportance]:
        """Get negative features for the candidate."""
        # Placeholder - in production, this would analyze actual candidate features
        return [
            FeatureImportance(feature="missing_certifications", importance=-0.30),
            FeatureImportance(feature="location_mismatch", importance=-0.15),
        ]
    
    def _get_shap_values(
        self,
        candidate_id: str,
        candidate_features: Optional[Dict[str, Any]]
    ) -> List[SHAPValue]:
        """Get SHAP values for the candidate."""
        # Placeholder - in production, this would use actual SHAP values
        return [
            SHAPValue(feature="skill_match", value=0.45, base_value=0.5),
            SHAPValue(feature="experience_match", value=0.32, base_value=0.5),
        ]
    
    def _generate_textual_explanation(
        self,
        candidate_id: str,
        prediction_score: float,
        top_features: List[FeatureImportance],
        negative_features: List[FeatureImportance]
    ) -> str:
        """Generate a textual explanation of the ranking."""
        explanation = f"Candidate {candidate_id} has a prediction score of {prediction_score:.2f}. "
        
        if top_features:
            explanation += "Key strengths include: "
            explanation += ", ".join([f"{f.feature} ({f.importance:.2f})" for f in top_features[:3]])
            explanation += ". "
        
        if negative_features:
            explanation += "Areas for improvement: "
            explanation += ", ".join([f"{f.feature} ({f.importance:.2f})" for f in negative_features[:2]])
            explanation += "."
        
        return explanation
explanation_service = ExplanationService()
