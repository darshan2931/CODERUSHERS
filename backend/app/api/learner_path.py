"""API endpoint for retrieving learner paths."""
import json
from pathlib import Path
from fastapi import APIRouter, HTTPException, Depends
from ..services.skill_mapper import SkillMapper
from ..services.path_generator import PathGenerator
from ..models.schemas import LearningPathResponse, JobTitleResponse
from ..auth.jwt_handler import get_current_user

router = APIRouter()

learner_profiles = {}


def load_taxonomy() -> dict:
    """Load taxonomy from JSON file."""
    taxonomy_path = Path("taxonomy.json")
    if not taxonomy_path.exists():
        raise HTTPException(status_code=500, detail="Taxonomy file not found")
    with open(taxonomy_path, "r") as f:
        return json.load(f)


@router.get("/learner-path/{user_id}", response_model=LearningPathResponse)
async def get_learner_path(
    user_id: str,
    current_user: str = Depends(get_current_user),
):
    """Get the personalized learning path for a user."""
    if user_id not in learner_profiles:
        raise HTTPException(status_code=404, detail="Learner profile not found. Upload a CV first.")

    profile = learner_profiles[user_id]
    taxonomy = load_taxonomy()
    path_generator = PathGenerator(taxonomy)

    path_data = path_generator.generate_path(
        skills=profile.get("skills", []),
        domain_scores=profile.get("domain_scores", {}),
        job_titles=profile.get("job_titles", []),
    )

    target_role = path_data.get("target_role")
    if target_role:
        target_role = JobTitleResponse(**target_role)

    return LearningPathResponse(
        user_id=user_id,
        experience_level=path_data["experience_level"],
        target_role=target_role,
        total_hours=path_data["total_hours"],
        path=path_data["path"],
        domain_scores=path_data["domain_scores"],
    )


def store_learner_profile(user_id: str, profile: dict):
    """Store learner profile for path generation."""
    learner_profiles[user_id] = profile
