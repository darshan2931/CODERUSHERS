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
    
    # Initialize path progress
    progress = {}
    
    # Skip skills are completed
    for skill in path_data["path"].get("skip", []):
        progress[skill] = "completed"
        
    # Flatten the remaining path for sequential progress tracking
    sequence = path_data["path"].get("foundation", []) + path_data["path"].get("primary_path", []) + path_data["path"].get("stretch", [])
    
    # Check if existing progress covers the current sequence
    existing_progress = json.loads(profile.path_progress_json) if profile.path_progress_json else {}
    
    for i, skill in enumerate(sequence):
        if skill in existing_progress:
            progress[skill] = existing_progress[skill]
        else:
            if i == 0 or (i > 0 and progress.get(sequence[i-1]) == "completed"):
                progress[skill] = "available"
            else:
                progress[skill] = "locked"

    profile.experience_level = path_data["experience_level"]
    profile.target_role_id = path_data["target_role"]["id"] if path_data["target_role"] else None
    profile.path_json = json.dumps(path_data["path"])
    profile.path_progress_json = json.dumps(progress)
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
        path_progress=progress,
        domain_scores=domain_scores,
    )

@router.post("/roadmap/toggle/{skill_name}")
async def toggle_skill_progress(
    skill_name: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(LearnerProfile).filter(LearnerProfile.user_id == current_user.id).first()
    if not profile or not profile.path_progress_json:
        raise HTTPException(status_code=404, detail="Path progress not found")
        
    progress = json.loads(profile.path_progress_json)
    if skill_name not in progress:
        raise HTTPException(status_code=404, detail="Skill not found in path")
        
    current_status = progress[skill_name]
    if current_status == "available":
        progress[skill_name] = "in-progress"
    elif current_status == "in-progress":
        progress[skill_name] = "completed"
        # Unlock next available skill
        path_dict = json.loads(profile.path_json)
        sequence = path_dict.get("foundation", []) + path_dict.get("primary_path", []) + path_dict.get("stretch", [])
        
        for i, s in enumerate(sequence):
            if s == skill_name and i + 1 < len(sequence):
                next_skill = sequence[i + 1]
                if progress.get(next_skill) == "locked":
                    progress[next_skill] = "available"
                break
    else:
        # If completed, reset to in-progress
        progress[skill_name] = "in-progress"
        
    profile.path_progress_json = json.dumps(progress)
    db.commit()
    
    return {"status": "success", "new_state": progress[skill_name], "progress": progress}

@router.get("/skills/{skill_name}")
async def get_skill_details(skill_name: str, request: Request):
    taxonomy = getattr(request.app.state, "taxonomy", {})
    skills = taxonomy.get("skills", [])
    
    # Search for the skill (case-insensitive)
    for skill in skills:
        if skill.get("name", "").lower() == skill_name.lower():
            # Inject mock resources
            skill_dict = dict(skill)
            skill_dict["mocked_resources"] = [
                {
                    "id": "res-1",
                    "title": f"Introduction to {skill.get('name')}",
                    "type": "video",
                    "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                    "free": True
                },
                {
                    "id": "res-2",
                    "title": f"Advanced {skill.get('name')} Techniques",
                    "type": "article",
                    "url": "https://wikipedia.org",
                    "free": True
                },
                {
                    "id": "res-3",
                    "title": f"Hands-on {skill.get('name')} Lab",
                    "type": "lab",
                    "url": "https://portswigger.net/web-security",
                    "free": False
                }
            ]
            return skill_dict
            
    raise HTTPException(status_code=404, detail="Skill not found")
