from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from pathlib import Path
from io import BytesIO
from pypdf import PdfReader
from docx import Document
import sys
from loguru import logger

# Add ml/src to path to import ML modules
ml_src_path = Path(__file__).parent.parent.parent.parent / "ml" / "src"
if str(ml_src_path) not in sys.path:
    sys.path.insert(0, str(ml_src_path))

from app.schemas import JobCreate, JobResponse
from app.dependencies import verify_recruiter

# Import ML modules
from src.preprocessing.job_parser import JobParser

router = APIRouter(prefix="/job", tags=["Job"])
job_parser = JobParser()


@router.post("/upload", response_model=JobResponse)
async def upload_job(
    file: UploadFile = File(...),
    current_user: dict = Depends(verify_recruiter)
):
    try:
        logger.info(f"Job upload from user {current_user.get('user_id')}")

        extension = file.filename.split(".")[-1].lower()

        content = await file.read()

        if extension == "txt":
            raw_text = content.decode("utf-8")

        elif extension == "pdf":
            pdf = PdfReader(BytesIO(content))
            raw_text = "\n".join(
                page.extract_text() or ""
                for page in pdf.pages
            )

        elif extension == "docx":
            document = Document(BytesIO(content))
            raw_text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        else:
            raise HTTPException(
                status_code=400,
                detail="Only PDF, DOCX and TXT files are supported."
            )

        job = job_parser.parse(raw_text)

        return JobResponse(
            raw_text=job.raw_text,
            required_skills=job.required_skills,
            preferred_skills=job.preferred_skills,
            soft_skills=job.soft_skills,
            experience_required=job.experience_required,
            title=job.title,
            company=job.company,
            location=job.location
        )

    except Exception as e:
        logger.exception(e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    """
    Upload and parse a job description.
    
    Args:
        job_data: JobCreate schema with job description
        current_user: Current authenticated user
        
    Returns:
        JobResponse with parsed job data
    """
    try:
        logger.info(f"Job upload from user {current_user.get('user_id')}")
        
        # Use the ML JobParser
        job = job_parser.parse(job_data.raw_text)
        
        # Override with provided metadata if available
        if job_data.title:
            job.title = job_data.title
        if job_data.company:
            job.company = job_data.company
        if job_data.location:
            job.location = job_data.location
        
        job_response = JobResponse(
            raw_text=job.raw_text,
            required_skills=job.required_skills,
            preferred_skills=job.preferred_skills,
            soft_skills=job.soft_skills,
            experience_required=job.experience_required,
            title=job.title,
            company=job.company,
            location=job.location
        )
        
        return job_response
        
    except Exception as e:
        logger.error(f"Job upload error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
