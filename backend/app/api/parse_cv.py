"""API endpoint for parsing CV/Resume files."""
import json
from fastapi import APIRouter, File, UploadFile, HTTPException, Depends
from sqlalchemy.orm import Session

from ..services.cv_parser import CVParser
from ..services.skill_mapper import SkillMapper
from ..models.schemas import CVParseResponse, SkillResponse, CertificationResponse, JobTitleResponse
from ..models.database import get_db
from ..models.user import User
from ..models.learner import LearnerProfile
from ..auth.jwt_handler import get_current_user

router = APIRouter()
skill_mapper = SkillMapper()


@router.post("/parse-cv", response_model=CVParseResponse)
async def parse_cv(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    file_content = await file.read()

    if not CVParser.validate_file(file_content, file.filename):
        raise HTTPException(status_code=400, detail="Invalid file. Upload PDF or DOCX, max 5MB.")

    text = CVParser.parse(file_content, file.filename)
    if not text:
        raise HTTPException(status_code=400, detail="Could not extract text from file")

    mapped_data = skill_mapper.map_cv(text)

    profile = db.query(LearnerProfile).filter(LearnerProfile.user_id == current_user.id).first()
    if profile:
        profile.skills_json = json.dumps(mapped_data["skills"])
        profile.certifications_json = json.dumps(mapped_data["certifications"])
        profile.job_titles_json = json.dumps(mapped_data["job_titles"])
        profile.domain_scores_json = json.dumps(mapped_data["domain_scores"])
        profile.cv_filename = file.filename
    else:
        profile = LearnerProfile(
            user_id=current_user.id,
            skills_json=json.dumps(mapped_data["skills"]),
            certifications_json=json.dumps(mapped_data["certifications"]),
            job_titles_json=json.dumps(mapped_data["job_titles"]),
            domain_scores_json=json.dumps(mapped_data["domain_scores"]),
            cv_filename=file.filename,
        )
        db.add(profile)
    db.commit()

    return CVParseResponse(
        user_id=current_user.id,
        skills=[SkillResponse(**s) for s in mapped_data["skills"]],
        certifications=[CertificationResponse(**c) for c in mapped_data["certifications"]],
        job_titles=[JobTitleResponse(**j) for j in mapped_data["job_titles"]],
        domain_scores=mapped_data["domain_scores"],
    )
