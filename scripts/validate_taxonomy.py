#!/usr/bin/env python3
"""Validate taxonomy.json against expected schema."""

import json
import sys
from pathlib import Path

TAXONOMY_PATH = Path(__file__).parent.parent / "taxonomy.json"

VALID_DOMAINS = {
    "Web Security",
    "Network Security",
    "DFIR",
    "SOC/SIEM",
    "Threat Hunting",
    "Malware/Reverse Engineering",
}

VALID_DIFFICULTIES = {"beginner", "intermediate", "advanced"}

REQUIRED_SKILL_FIELDS = ["id", "name", "domain", "difficulty", "prerequisites", "labs", "estimated_hours", "keywords"]


def load_taxonomy():
    try:
        with open(TAXONOMY_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        return None, str(e)


def validate(taxonomy):
    errors = []

    # Check version
    if "version" not in taxonomy:
        errors.append("Missing 'version' field")

    # Check domains
    if "domains" not in taxonomy:
        errors.append("Missing 'domains' field")
    else:
        for domain in taxonomy["domains"]:
            if domain not in VALID_DOMAINS:
                errors.append(f"Invalid domain: '{domain}' (expected one of {VALID_DOMAINS})")

    # Check skills
    if "skills" not in taxonomy:
        errors.append("Missing 'skills' field")
        return errors

    if not isinstance(taxonomy["skills"], list):
        errors.append("'skills' must be a list")
        return errors

    skill_ids = set()
    skill_names = {}

    for i, skill in enumerate(taxonomy["skills"]):
        prefix = f"skills[{i}]"

        # Required fields
        for field in REQUIRED_SKILL_FIELDS:
            if field not in skill:
                errors.append(f"{prefix}: missing required field '{field}'")

        # Unique ID
        skill_id = skill.get("id")
        if skill_id in skill_ids:
            errors.append(f"{prefix}: duplicate skill id '{skill_id}'")
        skill_ids.add(skill_id)

        # Unique name (case-insensitive)
        skill_name = skill.get("name", "").lower()
        if skill_name in skill_names:
            errors.append(f"{prefix}: duplicate skill name '{skill.get('name')}' (also at index {skill_names[skill_name]})")
        skill_names[skill_name] = i

        # Domain
        domain = skill.get("domain")
        if domain and domain not in VALID_DOMAINS:
            errors.append(f"{prefix}: invalid domain '{domain}'")

        # Difficulty
        difficulty = skill.get("difficulty")
        if difficulty and difficulty not in VALID_DIFFICULTIES:
            errors.append(f"{prefix}: invalid difficulty '{difficulty}' (expected one of {VALID_DIFFICULTIES})")

        # Prerequisites must reference existing skill IDs
        prereqs = skill.get("prerequisites", [])
        if not isinstance(prereqs, list):
            errors.append(f"{prefix}: prerequisites must be a list")
        else:
            for prereq in prereqs:
                if prereq not in skill_ids:
                    errors.append(f"{prefix}: references unknown prerequisite skill '{prereq}'")

        # Labs must be list
        labs = skill.get("labs", [])
        if not isinstance(labs, list):
            errors.append(f"{prefix}: labs must be a list")

        # Estimated hours
        hours = skill.get("estimated_hours")
        if not isinstance(hours, int) or hours < 0:
            errors.append(f"{prefix}: estimated_hours must be a non-negative integer")

        # Keywords
        keywords = skill.get("keywords", [])
        if not isinstance(keywords, list):
            errors.append(f"{prefix}: keywords must be a list")

    # Check for circular prerequisites
    # Build adjacency list
    adj = {sid: [] for sid in skill_ids}
    for skill in taxonomy["skills"]:
        for prereq in skill.get("prerequisites", []):
            adj[skill["id"]].append(prereq)

    # DFS for cycle detection
    visited = set()
    rec_stack = set()

    def has_cycle(node):
        visited.add(node)
        rec_stack.add(node)
        for neighbor in adj.get(node, []):
            if neighbor not in visited:
                if has_cycle(neighbor):
                    return True
            elif neighbor in rec_stack:
                return True
        rec_stack.remove(node)
        return False

    for skill_id in skill_ids:
        if skill_id not in visited:
            if has_cycle(skill_id):
                errors.append(f"Circular prerequisite dependency detected involving '{skill_id}'")

    return errors


def main():
    taxonomy, load_err = load_taxonomy()
    if load_err:
        print(f"ERROR: Failed to load taxonomy.json: {load_err}")
        sys.exit(1)

    errors = validate(taxonomy)

    if errors:
        print(f"Validation failed with {len(errors)} error(s):\n")
        for e in errors:
            print(f"  ERROR: {e}")
        sys.exit(1)

    print(f"taxonomy.json validated successfully.")
    print(f"  Version: {taxonomy.get('version', 'unknown')}")
    print(f"  Domains: {len(taxonomy.get('domains', []))}")
    print(f"  Skills: {len(taxonomy.get('skills', []))}")


if __name__ == "__main__":
    main()