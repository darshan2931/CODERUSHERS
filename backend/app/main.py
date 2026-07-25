"""PWNDORA Career Mapper - FastAPI Application."""
import json
from pathlib import Path
from contextlib import asynccontextmanager
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .models.database import engine, Base, SessionLocal
from .models.user import User
from .models.learner import LearnerProfile
from .api.auth import router as auth_router
from .api.parse_cv import router as parse_cv_router
from .api.learner_path import router as learner_path_router
from .api.mentor import router as mentor_router
from .models.schemas import HealthResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    taxonomy_path = Path("taxonomy.json")
    if taxonomy_path.exists():
        with open(taxonomy_path, "r") as f:
            app.state.taxonomy = json.load(f)
    else:
        app.state.taxonomy = {"skills": [], "domains": [], "certifications": [], "job_titles": []}
    yield


app = FastAPI(
    title="PWNDORA Career Mapper",
    description="CV-Powered Learning Path Engine for PWNDORA",
    version="1.0.0",
    lifespan=lifespan,
)

CORS_ORIGINS = [o.strip() for o in __import__("os").getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api", tags=["Authentication"])
app.include_router(parse_cv_router, prefix="/api", tags=["CV Parsing"])
app.include_router(learner_path_router, prefix="/api", tags=["Learner Path"])
app.include_router(mentor_router, prefix="/api/ai-mentor", tags=["AI Mentor"])


@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse()
