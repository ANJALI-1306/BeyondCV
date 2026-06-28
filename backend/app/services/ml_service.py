from pathlib import Path
from typing import Optional
import sys
import joblib
import numpy as np
import pandas as pd
from loguru import logger

# Add ml/src to path to import ML modules
ml_src_path = Path(__file__).parent.parent.parent.parent / "ml" / "src"
if str(ml_src_path) not in sys.path:
    sys.path.insert(0, str(ml_src_path))

from app.config import settings
from app.exceptions import ModelLoadError, FileNotFoundError


class MLService:
    """Service for managing ML model loading and inference."""
    
    _instance: Optional["MLService"] = None
    _model = None
    _feature_columns = None
    
    def __new__(cls):
        """Singleton pattern to ensure model is loaded only once."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize ML service and load model."""
        if self._model is None:
            self._load_model()
    
    def _load_model(self):
        """Load the ML model and feature columns."""
        try:
            model_path = Path(settings.ML_MODEL_PATH)
            if not model_path.exists():
                raise FileNotFoundError(
                    f"Model file not found at {model_path}",
                    details={"path": str(model_path)}
                )
            
            logger.info(f"Loading ML model from {model_path}")
            self._model = joblib.load(model_path)
            logger.info("ML model loaded successfully")
            
            # Load feature columns from training data
            feature_path = Path(settings.ML_FEATURE_PATH)
            if feature_path.exists():
                training_data = pd.read_parquet(feature_path)
                self._feature_columns = self._get_feature_columns(training_data)
                logger.info(f"Feature columns loaded: {len(self._feature_columns)} features")
            else:
                logger.warning(f"Feature file not found at {feature_path}")
            
        except Exception as e:
            logger.error(f"Failed to load ML model: {str(e)}")
            raise ModelLoadError(
                message="Failed to load ML model",
                details={"error": str(e)}
            )
    
    def _get_feature_columns(self, dataframe: pd.DataFrame) -> list:
        """Extract feature columns from training data."""
        leakage_columns = {
            "ranking_score",
            "semantic_norm",
            "skill_norm",
            "experience_norm",
            "career_norm",
            "behaviour_norm",
            "education_norm",
            "candidate_id",
            "relevance_label",
        }
        
        feature_columns = [
            col for col in dataframe.columns
            if col not in leakage_columns
        ]
        
        return feature_columns
    
    def get_model(self):
        """Get the loaded ML model."""
        if self._model is None:
            raise ModelLoadError("Model not loaded")
        return self._model
    
    def get_feature_columns(self) -> list:
        """Get the feature columns."""
        if self._feature_columns is None:
            raise ModelLoadError("Feature columns not loaded")
        return self._feature_columns
    
    def predict(self, features: pd.DataFrame) -> tuple:
        """
        Make predictions using the loaded model.
        
        Args:
            features: DataFrame with feature columns
            
        Returns:
            Tuple of (prediction_scores, predicted_labels)
        """
        try:
            model = self.get_model()
            
            # Ensure features are in the correct order
            feature_cols = self.get_feature_columns()
            
            # Handle missing columns
            missing_cols = set(feature_cols) - set(features.columns)
            if missing_cols:
                for col in missing_cols:
                    features[col] = 0.0
            
            X = features[feature_cols]
            
            # Make predictions
            probabilities = model.predict_proba(X)
            prediction_scores = probabilities.max(axis=1)
            predicted_labels = model.predict(X)
            
            return prediction_scores, predicted_labels
            
        except Exception as e:
            logger.error(f"Prediction failed: {str(e)}")
            raise ModelLoadError(
                message="Prediction failed",
                details={"error": str(e)}
            )
    
    def is_model_loaded(self) -> bool:
        """Check if model is loaded."""
        return self._model is not None


# Global instance
ml_service = MLService()
