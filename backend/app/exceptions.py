from fastapi import HTTPException, status
from typing import Optional, Any
from loguru import logger


class BeyondCVException(Exception):
    """Base exception for BeyondCV application."""
    
    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        details: Optional[dict] = None
    ):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        logger.error(f"{self.__class__.__name__}: {message} - Details: {details}")
        super().__init__(message)


class ModelLoadError(BeyondCVException):
    """Exception raised when model fails to load."""
    
    def __init__(self, message: str = "Failed to load ML model", details: Optional[dict] = None):
        super().__init__(
            message=message,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details=details
        )


class PredictionError(BeyondCVException):
    """Exception raised during prediction."""
    
    def __init__(self, message: str = "Prediction failed", details: Optional[dict] = None):
        super().__init__(
            message=message,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details=details
        )


class ParsingError(BeyondCVException):
    """Exception raised during parsing of resumes or job descriptions."""
    
    def __init__(self, message: str = "Parsing failed", details: Optional[dict] = None):
        super().__init__(
            message=message,
            status_code=status.HTTP_400_BAD_REQUEST,
            details=details
        )


class FileNotFoundError(BeyondCVException):
    """Exception raised when a required file is not found."""
    
    def __init__(self, message: str = "File not found", details: Optional[dict] = None):
        super().__init__(
            message=message,
            status_code=status.HTTP_404_NOT_FOUND,
            details=details
        )


class ValidationError(BeyondCVException):
    """Exception raised for validation errors."""
    
    def __init__(self, message: str = "Validation failed", details: Optional[dict] = None):
        super().__init__(
            message=message,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            details=details
        )


class FileUploadError(BeyondCVException):
    """Exception raised during file upload."""
    
    def __init__(self, message: str = "File upload failed", details: Optional[dict] = None):
        super().__init__(
            message=message,
            status_code=status.HTTP_400_BAD_REQUEST,
            details=details
        )
