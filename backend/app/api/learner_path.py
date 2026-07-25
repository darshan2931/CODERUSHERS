"""API endpoint for learner path generation."""
import json
from fastapi import APIRouter, HTTPException, Depends, Request
from sqlalchemy.orm import Session

from ..services.skill_mapper import SkillMapper
from ..services.path_generator import PathGenerator
from ..models.schemas import LearningPathResponse, JobTitleResponse
from ..models.database import get_db
from ..models.user import User
from ..models.learner import LearnerProfile
from ..auth.jwt_handler import get_current_user

router = APIRouter()
skill_mapper = SkillMapper()


@router.get("/learner-path", response_model=LearningPathResponse)
async def get_learner_path(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(LearnerProfile).filter(LearnerProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="No learner profile found. Upload a CV first.")

    skills = json.loads(profile.skills_json)
    certifications = json.loads(profile.certifications_json)
    job_titles = json.loads(profile.job_titles_json)
    domain_scores = json.loads(profile.domain_scores_json)

    generator = PathGenerator(skill_mapper.taxonomy)
    path_data = generator.generate_path(skills, domain_scores, job_titles)

    profile.experience_level = path_data["experience_level"]
    profile.target_role_id = path_data["target_role"]["id"] if path_data["target_role"] else None
    profile.path_json = json.dumps(path_data["path"])
    profile.total_hours = path_data["total_hours"]
    db.commit()

    target_role = None
    if path_data["target_role"]:
        target_role = JobTitleResponse(**path_data["target_role"])

    return LearningPathResponse(
        user_id=current_user.id,
        experience_level=path_data["experience_level"],
        target_role=target_role,
        total_hours=path_data["total_hours"],
        path=path_data["path"],
        domain_scores=domain_scores,
    )

@router.get("/skills/{skill_name}")
async def get_skill_details(skill_name: str, request: Request):
    taxonomy = getattr(request.app.state, "taxonomy", {})
    skills = taxonomy.get("skills", [])
    
    # Search for the skill (case-insensitive)
    for skill in skills:
        if skill.get("name", "").lower() == skill_name.lower():
            return skill
            
    raise HTTPException(status_code=404, detail="Skill not found")
