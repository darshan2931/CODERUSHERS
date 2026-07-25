#!/usr/bin/env python3
"""Seed the database with demo data for presentations."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "backend"))

from app.models.database import SessionLocal  # type: ignore
from app.models.user import User  # type: ignore
from app.models.learner import LearnerProfile  # type: ignore
from app.auth.jwt_handler import hash_password  # type: ignore
import json


def seed():
    db = SessionLocal()
    try:
        # Check if demo user already exists
        existing = db.query(User).filter(User.email == "demo@pwndora.ai").first()
        if existing:
            print("Demo user already exists. Skipping seed.")
            return

        # Create demo user
        user = User(
            email="demo@pwndora.ai",
            username="demo",
            hashed_password=hash_password("demo123"),
            full_name="Demo User",
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        # Create demo learner profile
        profile = LearnerProfile(
            user_id=user.id,
            skills_json=json.dumps([]),
            certifications_json=json.dumps([]),
            job_titles_json=json.dumps([]),
            domain_scores_json=json.dumps({
                "Web Security": 0.3,
                "Network Security": 0.1,
                "DFIR": 0.0,
                "SOC/SIEM": 0.0,
                "Threat Hunting": 0.0,
                "Malware/Reverse Engineering": 0.0,
            }),
            experience_level="beginner",
            target_role_id=None,
            path_json=json.dumps({
                "skip": [],
                "foundation": [],
                "primary_path": [],
                "stretch": [],
            }),
            total_hours=0,
        )
        db.add(profile)
        db.commit()

        print(f"Created demo user: {user.email} (password: demo123)")
        print(f"Created learner profile for user_id: {user.id}")

    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()