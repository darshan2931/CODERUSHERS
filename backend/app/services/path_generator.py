"""4-Tier Learning Path Generator service."""
from typing import Optional


class PathGenerator:
    """Generate personalized 4-tier learning paths."""

    DIFFICULTY_LEVELS = {
        "beginner": 1,
        "intermediate": 2,
        "advanced": 3,
    }

    def __init__(self, taxonomy: dict):
        """Initialize with taxonomy data."""
        self.taxonomy = taxonomy
        self.skills = {skill["id"]: skill for skill in taxonomy["skills"]}

    def get_experience_level(self, domain_scores: dict[str, float]) -> str:
        """Determine experience level from domain scores."""
        avg_score = sum(domain_scores.values()) / len(domain_scores) if domain_scores else 0

        if avg_score >= 0.7:
            return "advanced"
        elif avg_score >= 0.4:
            return "intermediate"
        else:
            return "beginner"

    def identify_target_role(self, job_titles: list[dict], domain_scores: dict[str, float]) -> Optional[dict]:
        """Identify the most likely target role."""
        if not job_titles:
            best_domain = max(domain_scores, key=domain_scores.get) if domain_scores else None
            for role in self.taxonomy.get("job_titles", []):
                if role["primary_domain"] == best_domain:
                    return role
            return self.taxonomy.get("job_titles", [None])[0]

        return job_titles[0]

    def generate_path(self, skills: list[dict], domain_scores: dict[str, float], job_titles: list[dict]) -> dict:
        """Generate 4-tier learning path."""
        experience_level = self.get_experience_level(domain_scores)
        target_role = self.identify_target_role(job_titles, domain_scores)

        learned_skill_ids = {s["skill_id"] for s in skills}

        skip = []
        foundation = []
        primary_path = []
        stretch = []

        for skill in self.taxonomy["skills"]:
            skill_id = skill["id"]
            difficulty = self.DIFFICULTY_LEVELS.get(skill["difficulty"], 1)

            if skill_id in learned_skill_ids:
                skip.append(skill["name"])
            else:
                prerequisites_met = all(
                    prereq in learned_skill_ids
                    for prereq in skill.get("prerequisites", [])
                )

                if not prerequisites_met:
                    foundation.append(skill["name"])
                elif difficulty == 1 and experience_level == "advanced":
                    skip.append(skill["name"])
                elif difficulty == 3 and experience_level == "beginner":
                    stretch.append(skill["name"])
                elif difficulty == 2 and experience_level == "beginner":
                    primary_path.append(skill["name"])
                elif difficulty == 2 and experience_level == "intermediate":
                    primary_path.append(skill["name"])
                elif difficulty == 3 and experience_level == "intermediate":
                    stretch.append(skill["name"])
                else:
                    primary_path.append(skill["name"])

        total_hours = sum(
            skill.get("estimated_hours", 0)
            for skill in self.taxonomy["skills"]
            if skill["name"] in foundation + primary_path + stretch
        )

        return {
            "experience_level": experience_level,
            "target_role": target_role,
            "total_hours": total_hours,
            "path": {
                "skip": skip,
                "foundation": foundation,
                "primary_path": primary_path,
                "stretch": stretch,
            },
            "domain_scores": domain_scores,
        }
