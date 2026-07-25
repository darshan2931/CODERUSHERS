"""API endpoint for parsing CV/Resume files."""
import uuid
from fastapi import APIRouter, File, UploadFile, HTTPException, Depends
from ..services.cv_parser import CVParser
from ..services.skill_mapper import SkillMapper
from ..models.schemas import CVParseResponse, SkillResponse, CertificationResponse, JobTitleResponse
from ..auth.jwt_handler import get_current_user
from .learner_path import store_learner_profile

router = APIRouter()

skill_mapper = SkillMapper()


@router.post("/parse-cv", response_model=CVParseResponse)
async def parse_cv(
    file: UploadFile = File(...),
    user_id: str = Depends(get_current_user),
):
    """Parse a CV/Resume and extract skills, certifications, and job titles."""
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    file_content = await file.read()

    if not CVParser.validate_file(file_content, file.filename):
        raise HTTPException(
            status_code=400,
            detail="Invalid file. Upload PDF or DOCX, max 5MB.",
        )

    text = CVParser.parse(file_content, file.filename)

    if not text:
        raise HTTPException(status_code=400, detail="Could not extract text from file")

    mapped_data = skill_mapper.map_cv(text)

    store_learner_profile(user_id, {
        "skills": mapped_data["skills"],
        "certifications": mapped_data["certifications"],
        "job_titles": mapped_data["job_titles"],
        "domain_scores": mapped_data["domain_scores"],
    })

    return CVParseResponse(
        user_id=user_id,
        skills=[SkillResponse(**s) for s in mapped_data["skills"]],
        certifications=[CertificationResponse(**c) for c in mapped_data["certifications"]],
        job_titles=[JobTitleResponse(**j) for j in mapped_data["job_titles"]],
        domain_scores=mapped_data["domain_scores"],
    )
