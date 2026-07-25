#!/usr/bin/env python3
"""Generate API documentation from FastAPI OpenAPI schema."""

import json
import sys
import urllib.request
from pathlib import Path

API_URL = "http://localhost:8000/openapi.json"
OUTPUT_DIR = Path(__file__).parent.parent / "docs"


def generate():
    OUTPUT_DIR.mkdir(exist_ok=True)

    try:
        print(f"Fetching OpenAPI schema from {API_URL}...")
        with urllib.request.urlopen(API_URL) as resp:
            schema = json.loads(resp.read().decode())

        output_file = OUTPUT_DIR / "api_reference.json"
        with open(output_file, "w") as f:
            json.dump(schema, f, indent=2)

        # Also generate a markdown summary
        md_file = OUTPUT_DIR / "api_reference.md"
        with open(md_file, "w") as f:
            f.write(generate_markdown(schema))

        print(f"API docs generated:")
        print(f"  {output_file}")
        print(f"  {md_file}")

    except urllib.error.URLError as e:
        print(f"ERROR: Could not connect to API at {API_URL}")
        print(f"  Is the backend running? (docker compose up -d)")
        sys.exit(1)
    except Exception as e:
        print(f"Failed to generate API docs: {e}")
        sys.exit(1)


def generate_markdown(schema: dict) -> str:
    lines = [
        "# PWNDORA Career Mapper - API Reference",
        "",
        f"Version: {schema.get('info', {}).get('version', 'unknown')}",
        f"Title: {schema.get('info', {}).get('title', 'unknown')}",
        "",
        "## Endpoints",
        ""
    ]

    paths = schema.get("paths", {})
    for path, methods in paths.items():
        for method, details in methods.items():
            if method.upper() in ("GET", "POST", "PUT", "DELETE", "PATCH"):
                summary = details.get("summary", "")
                description = details.get("description", "")
                lines.append(f"### {path = []
                lines.append(f"#### {method.upper()} {path}")
                if summary:
                    lines.append(f"*{summary}*")
                if description:
                    lines.append(f"\n{description}")
                lines.append("")

    return "\n".join(lines)


if __name__ == "__main__":
    generate()