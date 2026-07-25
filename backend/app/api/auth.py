"""API endpoints for user authentication."""
import re
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from ..models.database import get_db
from ..models.user import User
from ..models.learner import LearnerProfile
from ..models.schemas import UserRegisterRequest, UserLoginRequest, TokenResponse, UserProfileResponse
from ..auth.jwt_handler import hash_password, verify_password, create_token, get_current_user
from ..services.ai_mentor import AIMentor
from ..services.skill_mapper import SkillMapper
from ..services.path_generator import PathGenerator

router = APIRouter()


def validate_username(username: str) -> bool:
    return bool(re.match(r"^[a-zA-Z0-9_]{3,50}$", username))


@router.post("/auth/register", response_model=TokenResponse)
async def register(request: UserRegisterRequest, db: Session = Depends(get_db)):
    if not validate_username(request.username):
        raise HTTPException(status_code=400, detail="Username must be 3-50 characters, alphanumeric and underscores only")

    existing = db.query(User).filter((User.email == request.email) | (User.username == request.username)).first()
    if existing:
        if existing.email == request.email:
            raise HTTPException(status_code=409, detail="Email already registered")
        raise HTTPException(status_code=409, detail="Username already taken")

    user = User(
        email=request.email,
        username=request.username,
        hashed_password=hash_password(request.password),
        full_name=request.full_name,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_token(user.id)
    return TokenResponse(access_token=token, user_id=user.id, username=user.username)


@router.post("/auth/login", response_model=TokenResponse)
async def login(request: UserLoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email).first()
    if not user or not verify_password(request.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = create_token(user.id)
    return TokenResponse(access_token=token, user_id=user.id, username=user.username)


@router.get("/ai-mentor/advice-default")
async def get_ai_mentor_advice_default(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    skill_mapper = SkillMapper()
    generator = PathGenerator(skill_mapper.taxonomy)
    
    profile = db.query(LearnerProfile).filter(LearnerProfile.user_id == current_user.id).first()
    
    skills = []
    domain_scores = {}
    experience_level = "beginner"
    target_role = None
    
    if profile:
        import json
        skills = json.loads(profile.skills_json)
        domain_scores = json.loads(profile.domain_scores_json)
        experience_level = profile.experience_level
        if profile.target_role_id:
            target_role = next((r for r in skill_mapper.taxonomy.get("job_titles", []) if r["id"] == profile.target_role_id), None)
    
    learner_profile = {
        "skills": skills,
        "domain_scores": domain_scores,
        "experience_level": experience_level,
        "target_role": target_role,
    }
    
    mentor = AIMentor(skill_mapper.taxonomy, learner_profile)
    return mentor.get_advice("Please provide a specific question or topic you'd like guidance on")


@router.post("/ai-mentor/ask")
async def ask_ai_mentor(
    question: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    skill_mapper = SkillMapper()
    generator = PathGenerator(skill_mapper.taxonomy)
    
    profile = db.query(LearnerProfile).filter(LearnerProfile.user_id == current_user.id).first()
    
    skills = []
    domain_scores = {}
    experience_level = "beginner"
    target_role = None
    
    if profile:
        import json
        skills = json.loads(profile.skills_json)
        domain_scores = json.loads(profile.domain_scores_json)
        experience_level = profile.experience_level
        if profile.target_role_id:
            target_role = next((r for r in skill_mapper.taxonomy.get("job_titles", []) if r["id"] == profile.target_role_id), None)
    
    learner_profile = {
        "skills": skills,
        "domain_scores": domain_scores,
        "experience_level": experience_level,
        "target_role": target_role,
    }
    
    mentor = AIMentor(skill_mapper.taxonomy, learner_profile)
    return mentor.get_advice(question)


@router.post("/ai-mentor/ask")
async def ask_ai_mentor(
    question: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    skill_mapper = SkillMapper()
    generator = PathGenerator(skill_mapper.taxonomy)
    
    profile = db.query(LearnerProfile).filter(LearnerProfile.user_id == current_user.id).first()
    
    skills = []
    domain_scores = {}
    experience_level = "beginner"
    target_role = None
    
    if profile:
        import json
        skills = json.loads(profile.skills_json)
        domain_scores = json.loads(profile.domain_scores_json)
        experience_level = profile.experience_level
        if profile.target_role_id:
            target_role = next((r for r in skill_mapper.taxonomy.get("job_titles", []) if r["id"] == profile.target_role_id), None)
    
    learner_profile = {
        "skills": skills,
        "domain_scores": domain_scores,
        "experience_level": experience_level,
        "target_role": target_role,
    }
    
    mentor = AIMentor(skill_mapper.taxonomy, learner_profile)
    return mentor.get_advice(question)
