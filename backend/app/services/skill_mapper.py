"""ML Skill Mapper service for extracting and mapping cybersecurity skills."""
import json
import re
from pathlib import Path
from typing import Optional

import spacy


class SkillMapper:
    """Extract skills from CV text and map against taxonomy."""

    def __init__(self, taxonomy_path: str = None):
        """Initialize with taxonomy data."""
        self.nlp = spacy.load("en_core_web_sm")
        if taxonomy_path is None:
            app_root = Path(__file__).resolve().parent.parent.parent
            candidates = [
                app_root / "taxonomy.json",
                app_root.parent / "taxonomy.json",
            ]
            taxonomy_path = None
            for candidate in candidates:
                if candidate.exists():
                    taxonomy_path = str(candidate)
                    break
            if taxonomy_path is None:
                raise FileNotFoundError(f"Taxonomy file not found in: {[str(c) for c in candidates]}")
        self.taxonomy = self._load_taxonomy(taxonomy_path)
        self.skill_patterns = self._build_skill_patterns()

    def _load_taxonomy(self, path: str) -> dict:
        """Load taxonomy from JSON file."""
        taxonomy_path = Path(path)
        if not taxonomy_path.exists():
            raise FileNotFoundError(f"Taxonomy file not found: {path}")
        with open(taxonomy_path, "r") as f:
            return json.load(f)

    def _build_skill_patterns(self) -> dict:
        """Build regex patterns for skill matching."""
        patterns = {}
        for skill in self.taxonomy["skills"]:
            keywords = skill.get("keywords", [])
            patterns[skill["id"]] = {
                "name": skill["name"],
                "domain": skill["domain"],
                "difficulty": skill["difficulty"],
                "patterns": [re.compile(re.escape(kw), re.IGNORECASE) for kw in keywords],
            }
        return patterns

    def extract_skills(self, text: str) -> list[dict]:
        """Extract skills from CV text using NLP and pattern matching."""
        doc = self.nlp(text)
        found_skills = []

        for skill_id, skill_info in self.skill_patterns.items():
            confidence = 0.0
            matches = []

            for pattern in skill_info["patterns"]:
                if pattern.search(text):
                    confidence += 0.2
                    matches.append(pattern.pattern)

            if confidence > 0:
                confidence = min(confidence, 1.0)
                found_skills.append({
                    "skill_id": skill_id,
                    "name": skill_info["name"],
                    "domain": skill_info["domain"],
                    "difficulty": skill_info["difficulty"],
                    "confidence": round(confidence, 2),
                    "matched_keywords": matches,
                })

        return found_skills

    def extract_certifications(self, text: str) -> list[dict]:
        """Extract certifications from CV text."""
        found_certs = []
        text_upper = text.upper()

        for cert in self.taxonomy.get("certifications", []):
            if cert["name"].upper() in text_upper:
                found_certs.append(cert)

        return found_certs

    def extract_job_titles(self, text: str) -> list[dict]:
        """Extract job titles from CV text."""
        found_titles = []

        for role in self.taxonomy.get("job_titles", []):
            if role["title"].lower() in text.lower():
                found_titles.append(role)

        return found_titles

    def calculate_domain_scores(self, skills: list[dict]) -> dict[str, float]:
        """Calculate proficiency scores for each domain."""
        domain_counts = {domain: 0 for domain in self.taxonomy["domains"]}
        domain_max = {domain: 0 for domain in self.taxonomy["domains"]}

        for skill in self.taxonomy["skills"]:
            domain_max[skill["domain"]] += 1

        for skill in skills:
            domain = skill["domain"]
            if domain in domain_counts:
                domain_counts[domain] += skill["confidence"]

        scores = {}
        for domain in self.taxonomy["domains"]:
            if domain_max[domain] > 0:
                scores[domain] = round(domain_counts[domain] / domain_max[domain], 2)
            else:
                scores[domain] = 0.0

        return scores

    def map_cv(self, text: str) -> dict:
        """Full CV mapping pipeline."""
        skills = self.extract_skills(text)
        certifications = self.extract_certifications(text)
        job_titles = self.extract_job_titles(text)
        domain_scores = self.calculate_domain_scores(skills)

        return {
            "skills": skills,
            "certifications": certifications,
            "job_titles": job_titles,
            "domain_scores": domain_scores,
        }
