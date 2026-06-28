# BeyondCV Backend

FastAPI backend for the BeyondCV AI Recruitment Platform.

## Features

- **FastAPI** with async support
- **Pydantic v2** for data validation
- **Dependency Injection** for clean architecture
- **Modular Architecture** with separated services
- **Logging** with Loguru
- **Exception Handling** with custom exceptions
- **OpenAPI/Swagger** documentation
- **CORS** support
- **Environment Variables** configuration

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Copy `.env.example` to `.env` and configure your settings:

```bash
cp .env.example .env
```

## Running the Application

```bash
python -m app.main
```

Or using uvicorn directly:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`

## Project Structure

```
backend/
├── app/
│   ├── api/              # API endpoints
│   ├── services/         # Business logic services
│   ├── schemas/          # Pydantic models
│   ├── config.py         # Configuration
│   ├── dependencies.py   # FastAPI dependencies
│   ├── exceptions.py     # Custom exceptions
│   ├── logger_config.py  # Logging configuration
│   └── main.py           # Application entry point
├── requirements.txt
└── README.md
```

## API Endpoints

### Ranking
- `POST /api/rank/` - Rank candidates for a job

### Candidate
- `POST /api/candidate/upload` - Upload and parse resume
- `POST /api/candidate/` - Create candidate from JSON
- `GET /api/candidate/{id}` - Get candidate by ID

### Job
- `POST /api/job/upload` - Upload and parse job description

### Explainability
- `GET /api/explain/candidate/{id}` - Get SHAP explanation

### Analytics
- `GET /api/analytics/` - Get analytics data

### Copilot
- `POST /api/copilot/` - Recruiter copilot

## Development

The backend is designed to integrate with the existing ML pipeline in the `ml/` directory. The ML model is loaded once during startup and cached for subsequent requests.

## Phase Status

- ✅ Phase 1: Backend Skeleton (Complete)
- ⏳ Phase 2: ML Integration (Pending)
- ⏳ Phase 3: API Endpoints (Pending)
- ⏳ Phase 4: Frontend (Pending)
- ⏳ Phase 5: Frontend API Integration (Pending)
- ⏳ Phase 6: Authentication (Pending)
- ⏳ Phase 7: Deployment (Pending)
