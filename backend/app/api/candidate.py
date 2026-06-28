from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from typing import Optional
from loguru import logger

from app.schemas import Candidate, CandidateCreate, CandidateResponse
from app.services.candidate_service import CandidateService
from app.services.storage import storage
from app.dependencies import verify_recruiter

router = APIRouter(prefix="/candidate", tags=["Candidate"])
candidate_service = CandidateService()


@router.post("/upload", response_model=Candidate)
async def upload_resume(
    file: UploadFile = File(...),
    current_user: dict = Depends(verify_recruiter)
):
    """
    Upload and parse a resume file.
    
    Args:
        file: Resume file (PDF, DOCX, or TXT)
        current_user: Current authenticated user
        
    Returns:
        Candidate with parsed resume data
    """
    try:
        logger.info(f"Resume upload from user {current_user.get('user_id')}")
        
        # Validate file type
        allowed_types = ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "text/plain"]
        if file.content_type not in allowed_types:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid file type. Allowed types: {allowed_types}"
            )
        
        # Save file
        from pathlib import Path
        upload_dir = Path("uploads")
        upload_dir.mkdir(exist_ok=True)
        
        file_path = upload_dir / file.filename
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Parse resume
        candidate = await candidate_service.parse_resume(str(file_path))
        
        # Store candidate in memory
        storage.store_candidate(candidate)
        
        return candidate
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Resume upload error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.post("/", response_model=Candidate)
async def create_candidate(
    candidate_data: CandidateCreate,
    current_user: dict = Depends(verify_recruiter)
):
    """
    Create a candidate from JSON data.
    
    Args:
        candidate_data: CandidateCreate schema with candidate data
        current_user: Current authenticated user
        
    Returns:
        Candidate object
    """
    try:
        logger.info(f"Candidate creation from user {current_user.get('user_id')}")
        candidate = await candidate_service.create_candidate(candidate_data)
        
        # Store candidate in memory
        storage.store_candidate(candidate)
        
        return candidate
    except Exception as e:
        logger.error(f"Candidate creation error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/{candidate_id}", response_model=CandidateResponse)
async def get_candidate(
    candidate_id: str,
    current_user: dict = Depends(verify_recruiter)
):
    """
    Get a candidate by ID.
    
    Args:
        candidate_id: ID of the candidate
        current_user: Current authenticated user
        
    Returns:
        CandidateResponse with candidate data
    """
    try:
        logger.info(f"Fetching candidate {candidate_id} by user {current_user.get('user_id')}")
        
        # Try to get from storage first
        candidate = storage.get_candidate(candidate_id)
        
        if candidate:
            return CandidateResponse(
                candidate_id=candidate.candidate_id,
                headline=candidate.headline,
                summary=candidate.summary,
                years_of_experience=candidate.years_of_experience,
                current_title=candidate.current_title,
                current_company=candidate.current_company,
                skills=[
                    {
                        "name": skill.name,
                        "proficiency": skill.proficiency,
                        "endorsements": skill.endorsements,
                        "duration_months": skill.duration_months
                    }
                    for skill in candidate.skills
                ],
                education=[
                    {
                        "institution": edu.institution,
                        "degree": edu.degree,
                        "field_of_study": edu.field_of_study,
                        "start_year": edu.start_year,
                        "end_year": edu.end_year,
                        "grade": edu.grade,
                        "tier": edu.tier
                    }
                    for edu in candidate.education
                ],
                career_history=[
                    {
                        "company": career.company,
                        "title": career.title,
                        "start_date": career.start_date,
                        "end_date": career.end_date,
                        "duration_months": career.duration_months,
                        "is_current": career.is_current,
                        "industry": career.industry,
                        "company_size": career.company_size,
                        "description": career.description
                    }
                    for career in candidate.career_history
                ]
            )
        
        # If not in storage, return error
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Candidate {candidate_id} not found"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get candidate error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("/", response_model=list[CandidateResponse])
async def list_candidates(
    current_user: dict = Depends(verify_recruiter)
):
    """
    List all candidates.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        List of CandidateResponse objects
    """
    try:
        logger.info(f"Listing candidates for user {current_user.get('user_id')}")
        
        candidates = storage.get_all_candidates()
        
        return [
            CandidateResponse(
                candidate_id=candidate.candidate_id,
                headline=candidate.headline,
                summary=candidate.summary,
                years_of_experience=candidate.years_of_experience,
                current_title=candidate.current_title,
                current_company=candidate.current_company,
                skills=[
                    {
                        "name": skill.name,
                        "proficiency": skill.proficiency,
                        "endorsements": skill.endorsements,
                        "duration_months": skill.duration_months
                    }
                    for skill in candidate.skills
                ],
                education=[
                    {
                        "institution": edu.institution,
                        "degree": edu.degree,
                        "field_of_study": edu.field_of_study,
                        "start_year": edu.start_year,
                        "end_year": edu.end_year,
                        "grade": edu.grade,
                        "tier": edu.tier
                    }
                    for edu in candidate.education
                ],
                career_history=[
                    {
                        "company": career.company,
                        "title": career.title,
                        "start_date": career.start_date,
                        "end_date": career.end_date,
                        "duration_months": career.duration_months,
                        "is_current": career.is_current,
                        "industry": career.industry,
                        "company_size": career.company_size,
                        "description": career.description
                    }
                    for career in candidate.career_history
                ]
            )
            for candidate in candidates
        ]
        
    except Exception as e:
        logger.error(f"List candidates error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
