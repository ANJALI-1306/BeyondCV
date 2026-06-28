from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application configuration using environment variables."""
    
    # Application
    APP_NAME: str = "BeyondCV API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ]
    
    # ML Model Paths
    ML_MODEL_PATH: str = "../ml/models/ranker_model.pkl"
    ML_FEATURE_PATH: str = "../ml/outputs/training/training_dataset.parquet"
    ML_EMBEDDINGS_PATH: str = "../ml/outputs/embeddings/candidate_embeddings.npz"
    ML_SHAP_VALUES_PATH: str = "../ml/outputs/explainability/shap_values.pkl"
    ML_OUTPUT_DIR: str = "../ml/outputs"
    
    # File Upload
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_FILE_TYPES: List[str] = ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "text/plain"]
    UPLOAD_DIR: str = "uploads"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"
    
    # JWT Authentication
    SECRET_KEY: str = "your-secret-key-change-in-production-use-environment-variable"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
