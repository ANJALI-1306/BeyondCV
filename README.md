# BeyondCV - AI Recruitment Platform

An intelligent recruitment platform that uses machine learning to rank candidates, analyze resumes, and provide AI-powered insights for hiring decisions.

## Features

- **AI-Powered Candidate Ranking**: ML model ranks candidates based on job descriptions
- **Resume Parsing**: Extract structured data from PDF, DOCX, and TXT resumes
- **Job Description Analysis**: Parse and analyze job requirements
- **SHAP Explainability**: Understand why candidates are ranked the way they are
- **AI Copilot**: Chat interface for asking recruitment-related questions
- **Real-time Analytics**: Dashboard with recruitment metrics
- **Authentication**: JWT-based secure authentication system

## Tech Stack

### Backend
- FastAPI (Python web framework)
- scikit-learn (ML models)
- SHAP (Model explainability)
- sentence-transformers (Text embeddings)
- JWT (Authentication)

### Frontend
- React 18 with TypeScript
- Vite (Build tool)
- TailwindCSS (Styling)
- ShadCN UI (Components)
- React Query (Data fetching)
- Axios (HTTP client)

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Python 3.11+ (for local development)
- Node.js 20+ (for local development)

### Using Docker (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd BeyondCV
```

2. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Deploy using Docker Compose:
```bash
chmod +x deploy.sh
./deploy.sh
```

Or manually:
```bash
docker-compose up -d
```

4. Access the application:
- Frontend: http://localhost
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Local Development

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Default Credentials

- Username: `admin`
- Password: `admin123`

**Important**: Change these credentials in production by updating the `USERS_DB` in `backend/app/services/auth_service.py`.

## Project Structure

```
BeyondCV/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/           # API endpoints
│   │   ├── services/      # Business logic
│   │   ├── schemas/       # Pydantic models
│   │   └── config.py      # Configuration
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/    # Reusable components
│   │   ├── pages/         # Page components
│   │   ├── hooks/         # React Query hooks
│   │   ├── services/      # API services
│   │   └── contexts/      # React contexts
│   ├── nginx.conf
│   └── Dockerfile
├── ml/                     # ML models and outputs
├── docker-compose.yml
└── deploy.sh
```

## API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user

### Ranking
- `POST /api/ranking/batch` - Batch rank candidates
- `POST /api/ranking/rank` - Rank single candidate

### Candidates
- `GET /api/candidates` - Get all candidates
- `GET /api/candidates/{id}` - Get candidate by ID
- `POST /api/candidates/upload` - Upload resume
- `POST /api/candidates` - Create candidate

### Jobs
- `POST /api/jobs/upload` - Upload job description
- `POST /api/jobs/parse` - Parse job from text

### Explainability
- `GET /api/explainability` - Get SHAP explanation

### Analytics
- `GET /api/analytics` - Get analytics data

### Copilot
- `POST /api/copilot` - Ask copilot question

## Environment Variables

See `.env.example` for all available configuration options.

Key variables:
- `SECRET_KEY`: JWT secret key (change in production)
- `DEBUG`: Enable debug mode
- `CORS_ORIGINS`: Allowed CORS origins
- `ML_MODEL_PATH`: Path to ML model file

## Deployment

The application is containerized and can be deployed using Docker Compose:

```bash
docker-compose up -d
```

For production deployment:
1. Set `DEBUG=False` in environment variables
2. Use a strong `SECRET_KEY`
3. Configure proper CORS origins
4. Set up SSL/TLS certificates
5. Use a production-grade database instead of in-memory storage

## License

MIT License
