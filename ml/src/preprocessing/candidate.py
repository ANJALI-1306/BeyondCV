from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Skill:
    name: str
    proficiency: str
    endorsements: int
    duration_months: int


@dataclass
class Education:
    institution: str
    degree: str
    field_of_study: str
    start_year: Optional[int]
    end_year: Optional[int]
    grade: str
    tier: str


@dataclass
class CareerEntry:
    company: str
    title: str
    start_date: Optional[str]
    end_date: Optional[str]
    duration_months: int
    is_current: bool
    industry: str
    company_size: str
    description: str


@dataclass
class Certification:
    name: str
    issuer: str
    issue_date: Optional[str]
    expiry_date: Optional[str]
    credential_id: str


@dataclass
class Language:
    language: str
    proficiency: str


@dataclass
class SalaryRange:
    min: float
    max: float


@dataclass
class RedrobSignals:
    profile_completeness_score: float
    signup_date: str
    last_active_date: str
    open_to_work_flag: bool
    profile_views_received_30d: int
    applications_submitted_30d: int
    recruiter_response_rate: float
    avg_response_time_hours: float
    skill_assessment_scores: dict
    connection_count: int
    endorsements_received: int
    notice_period_days: int
    expected_salary_range_inr_lpa: SalaryRange
    preferred_work_mode: str
    willing_to_relocate: bool
    github_activity_score: float
    search_appearance_30d: int
    saved_by_recruiters_30d: int
    interview_completion_rate: float
    offer_acceptance_rate: float
    verified_email: bool
    verified_phone: bool
    linkedin_connected: bool


@dataclass
class Candidate:
    candidate_id: str
    headline: str
    summary: str
    years_of_experience: float
    current_title: str
    current_company: str
    current_industry: str
    career_history: list[CareerEntry] = field(default_factory=list)
    education: list[Education] = field(default_factory=list)
    skills: list[Skill] = field(default_factory=list)
    certifications: list[Certification] = field(default_factory=list)
    languages: list[Language] = field(default_factory=list)
    redrob_signals: RedrobSignals | None = None