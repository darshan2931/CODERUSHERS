"""PWNDORA Career Mapper - FastAPI Application."""
import json
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.parse_cv import router as parse_cv_router
from .api.learner_path import router as learner_path_router
from .auth.jwt_handler import create_demo_token
from .models.schemas import HealthResponse, TokenResponse

app = FastAPI(
    title="PWNDORA Career Mapper",
    description="CV-Powered Learning Path Engine for PWNDORA",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(parse_cv_router, prefix="/api", tags=["CV Parsing"])
app.include_router(learner_path_router, prefix="/api", tags=["Learner Path"])


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse()


@app.post("/api/auth/token", response_model=TokenResponse)
async def get_token():
    """Get a demo JWT token for testing."""
    token = create_demo_token()
    return TokenResponse(access_token=token)


@app.on_event("startup")
async def load_taxonomy():
    """Load taxonomy on startup."""
    taxonomy_path = Path("taxonomy.json")
    if taxonomy_path.exists():
        with open(taxonomy_path, "r") as f:
            app.state.taxonomy = json.load(f)
    else:
        app.state.taxonomy = {"skills": [], "domains": []}
