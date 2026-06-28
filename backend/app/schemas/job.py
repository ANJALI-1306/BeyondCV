from pydantic import BaseModel, Field
from typing import List, Optional


class JobDescription(BaseModel):
    raw_text: str
    required_skills: List[str] = Field(default_factory=list)
    preferred_skills: List[str] = Field(default_factory=list)
    soft_skills: List[str] = Field(default_factory=list)
    experience_required: Optional[float] = None
    title: str = ""
    company: str = ""
    location: str = ""


class JobCreate(BaseModel):
    """Schema for creating a job description."""
    raw_text: str
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None


class JobResponse(BaseModel):
    """Schema for job response."""
    raw_text: str
    required_skills: List[str]
    preferred_skills: List[str]
    soft_skills: List[str]
    experience_required: Optional[float]
    title: str
    company: str
    location: str
