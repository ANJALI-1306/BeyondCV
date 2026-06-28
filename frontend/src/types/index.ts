export interface Skill {
  name: string;
  proficiency: string;
  endorsements: number;
  duration_months: number;
}

export interface Education {
  institution: string;
  degree: string;
  field_of_study: string;
  start_year?: number;
  end_year?: number;
  grade: string;
  tier: string;
}

export interface CareerEntry {
  company: string;
  title: string;
  start_date?: string;
  end_date?: string;
  duration_months: number;
  is_current: boolean;
  industry: string;
  company_size: string;
  description: string;
}

export interface Certification {
  name: string;
  issuer: string;
  issue_date?: string;
  expiry_date?: string;
  credential_id: string;
}

export interface Language {
  language: string;
  proficiency: string;
}

export interface SalaryRange {
  min: number;
  max: number;
}

export interface RedrobSignals {
  profile_completeness_score: number;
  signup_date: string;
  last_active_date: string;
  open_to_work_flag: boolean;
  profile_views_received_30d: number;
  applications_submitted_30d: number;
  recruiter_response_rate: number;
  avg_response_time_hours: number;
  skill_assessment_scores: Record<string, any>;
  connection_count: number;
  endorsements_received: number;
  notice_period_days: number;
  expected_salary_range_inr_lpa: SalaryRange;
  preferred_work_mode: string;
  willing_to_relocate: boolean;
  github_activity_score: number;
  search_appearance_30d: number;
  saved_by_recruiters_30d: number;
  interview_completion_rate: number;
  offer_acceptance_rate: number;
  verified_email: boolean;
  verified_phone: boolean;
  linkedin_connected: boolean;
}

export interface Candidate {
  candidate_id: string;
  headline: string;
  summary: string;
  years_of_experience: number;
  current_title: string;
  current_company: string;
  current_industry: string;
  career_history: CareerEntry[];
  education: Education[];
  skills: Skill[];
  certifications: Certification[];
  languages: Language[];
  redrob_signals: RedrobSignals;
}

export interface CandidateResponse {
  candidate_id: string;
  headline: string;
  summary: string;
  years_of_experience: number;
  current_title: string;
  current_company: string;
  skills: Skill[];
  education: Education[];
  career_history: CareerEntry[];
  prediction_score?: number;
  ranking?: number;
}

export interface JobDescription {
  raw_text: string;
  required_skills: string[];
  preferred_skills: string[];
  soft_skills: string[];
  experience_required?: number;
  title: string;
  company: string;
  location: string;
}

export interface JobResponse {
  raw_text: string;
  required_skills: string[];
  preferred_skills: string[];
  soft_skills: string[];
  experience_required?: number;
  title: string;
  company: string;
  location: string;
}

export interface RankingRequest {
  job_description: string;
  candidates: Record<string, any>[];
}

export interface RankingResult {
  candidate_id: string;
  prediction_score: number;
  predicted_label: number;
  ranking: number;
  features: Record<string, any>;
}

export interface RankingResponse {
  job_description: string;
  total_candidates: number;
  ranked_candidates: RankingResult[];
  average_score: number;
  generated_at: string;
}

export interface FeatureImportance {
  feature: string;
  importance: number;
}

export interface SHAPValue {
  feature: string;
  value: number;
  base_value: number;
}

export interface ExplanationResponse {
  candidate_id: string;
  prediction_score: number;
  ranking?: number;
  top_features: FeatureImportance[];
  negative_features: FeatureImportance[];
  shap_values: SHAPValue[];
  waterfall_image_path?: string;
  textual_explanation: string;
}

export interface Analytics {
  total_candidates: number;
  average_score: number;
  feature_importance: Array<{
    feature: string;
    importance: number;
  }>;
  top_skills: Array<{
    skill: string;
    count: number;
  }>;
  experience_distribution: Record<string, number>;
  hiring_funnel: {
    total_candidates: number;
    screened: number;
    interviewed: number;
    offered: number;
    hired: number;
  };
  distribution: {
    high: number;
    medium: number;
    low: number;
  };
}

export interface CopilotRequest {
  question: string;
  candidate_ids: string[];
  context: Record<string, any>;
}

export interface CopilotResponse {
  answer: string;
  supporting_data: Record<string, any>;
  confidence: number;
  candidates_analyzed: number;
}

export interface LoginRequest {
  username: string;
  password: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  username: string;
}

export interface UserResponse {
  username: string;
  email: string;
}
