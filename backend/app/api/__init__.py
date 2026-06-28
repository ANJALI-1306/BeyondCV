from fastapi import APIRouter
from app.api import ranking, candidate, explainability, analytics, copilot, job, auth

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(ranking.router)
api_router.include_router(candidate.router)
api_router.include_router(explainability.router)
api_router.include_router(analytics.router)
api_router.include_router(copilot.router)
api_router.include_router(job.router)
