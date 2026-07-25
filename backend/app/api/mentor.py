"""API endpoints for AI Mentor."""
import json
from pydantic import BaseModel
from fastapi import APIRouter, HTTPException, Depends, Request
from sqlalchemy.orm import Session

from ..models.database import get_db
from ..models.user import User
from ..models.learner import LearnerProfile
from ..auth.jwt_handler import get_current_user
from ..services.ai_mentor import AIMentor

router = APIRouter()

class MentorRequest(BaseModel):
    question: str

class MentorResponse(BaseModel):
    text: str

@router.post("/ask", response_model=MentorResponse)
async def ask_mentor(
    mentor_req: MentorRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    profile = db.query(LearnerProfile).filter(LearnerProfile.user_id == current_user.id).first()
    
    context = {}
    if profile:
        context["experience_level"] = profile.experience_level
        try:
            skills_list = json.loads(profile.skills_json)
            # Convert string skills to dicts for AI mentor's _get_skills_from_context
            context["skills"] = [{"name": s} if isinstance(s, str) else s for s in skills_list]
        except Exception:
            context["skills"] = []
            
        try:
            path_steps = json.loads(profile.path_json)
            context["roadmap"] = path_steps
            context["target_role"] = {"title": profile.target_role_id} if profile.target_role_id else {}
        except Exception:
            pass

    taxonomy = getattr(request.app.state, "taxonomy", {})
    
    mentor = AIMentor(taxonomy=taxonomy, learner_profile=context)
    try:
        advice = mentor.get_advice(mentor_req.question, context)
        return MentorResponse(text=advice)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Mentor Error: {str(e)}")
