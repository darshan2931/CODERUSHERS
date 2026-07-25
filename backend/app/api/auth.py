"""API endpoints for user authentication."""
import re
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from ..models.database import get_db
from ..models.user import User
from ..models.schemas import UserRegisterRequest, UserLoginRequest, TokenResponse, UserProfileResponse
from ..auth.jwt_handler import hash_password, verify_password, create_token, get_current_user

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


@router.get("/auth/me", response_model=UserProfileResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return UserProfileResponse(
        id=current_user.id,
        email=current_user.email,
        username=current_user.username,
        full_name=current_user.full_name,
        created_at=current_user.created_at.isoformat(),
    )
