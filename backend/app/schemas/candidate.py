from pydantic import BaseModel, Field
from typing import List, Optional


class Skill(BaseModel):
    name: str
    proficiency: str = ""
    endorsements: int = 0
    duration_months: int = 0


class Education(BaseModel):
    institution: str
    degree: str
    field_of_study: str = ""
    start_year: Optional[int] = None
    end_year: Optional[int] = None
    grade: str = ""
    tier: str = ""


class CareerEntry(BaseModel):
    company: str
    title: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    duration_months: int = 0
    is_current: bool = False
    industry: str = ""
    company_size: str = ""
    description: str = ""


class Certification(BaseModel):
    name: str
    issuer: str = ""
    issue_date: Optional[str] = None
    expiry_date: Optional[str] = None
    credential_id: str = ""


class Language(BaseModel):
    language: str
    proficiency: str = ""


class SalaryRange(BaseModel):
    min: float = 0.0
    max: float = 0.0


class RedrobSignals(BaseModel):
    profile_completeness_score: float = 0.0
    signup_date: str = ""
    last_active_date: str = ""
    open_to_work_flag: bool = False
    profile_views_received_30d: int = 0
    applications_submitted_30d: int = 0
    recruiter_response_rate: float = 0.0
    avg_response_time_hours: float = 0.0
    skill_assessment_scores: dict = {}
    connection_count: int = 0
    endorsements_received: int = 0
    notice_period_days: int = 0
    expected_salary_range_inr_lpa: SalaryRange = Field(default_factory=SalaryRange)
    preferred_work_mode: str = ""
    willing_to_relocate: bool = False
    github_activity_score: float = 0.0
    search_appearance_30d: int = 0
    saved_by_recruiters_30d: int = 0
    interview_completion_rate: float = 0.0
    offer_acceptance_rate: float = 0.0
    verified_email: bool = False
    verified_phone: bool = False
    linkedin_connected: bool = False


class Candidate(BaseModel):
    candidate_id: str

    name: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    linkedin_url: str = ""
    github_url: str = ""
    portfolio_url: str = ""

    headline: str = ""
    summary: str = ""
    years_of_experience: float = 0.0
    current_title: str = ""
    current_company: str = ""
    current_industry: str = ""

    career_history: List[CareerEntry] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)
    skills: List[Skill] = Field(default_factory=list)
    certifications: List[Certification] = Field(default_factory=list)
    languages: List[Language] = Field(default_factory=list)
    redrob_signals: RedrobSignals = Field(default_factory=RedrobSignals)


class CandidateCreate(BaseModel):
    profile: dict = Field(default_factory=dict)
    skills: List[dict] = Field(default_factory=list)
    education: List[dict] = Field(default_factory=list)
    career_history: List[dict] = Field(default_factory=list)
    certifications: List[dict] = Field(default_factory=list)
    languages: List[dict] = Field(default_factory=list)
    redrob_signals: dict = Field(default_factory=dict)


class CandidateResponse(BaseModel):
    candidate_id: str

    name: str = ""
    email: str = ""
    phone: str = ""
    location: str = ""
    linkedin_url: str = ""
    github_url: str = ""
    portfolio_url: str = ""

    headline: str
    summary: str
    years_of_experience: float
    current_title: str
    current_company: str

    skills: List[Skill]
    education: List[Education]
    career_history: List[CareerEntry]

    prediction_score: Optional[float] = None
    ranking: Optional[int] = None