# Contributing to PWNDORA Career Mapper

## Development Setup

1. Clone the repository
2. Copy `.env.example` to `.env` and fill in your values
3. Run `docker-compose up --build` for full stack
4. Or manually:
   - Backend: `cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload`
   - Frontend: `cd frontend && npm install && npm run dev`

## Branch Strategy

- `main` — production-ready code
- `develop` — integration branch
- `feature/<name>` — new features
- `bugfix/<name>` — bug fixes

## Pull Requests

Every PR should:
- Build successfully
- Pass all tests (`make test`)
- Update documentation if needed
- Follow coding standards (lint, typecheck)
- Have at least 1 approval

## Commit Convention

- `feat:` — new feature
- `fix:` — bug fix
- `docs:` — documentation
- `refactor:` — code refactoring
- `test:` — adding tests
- `chore:` — maintenance tasks

## Code Review

- Minimum 1 approval required
- No direct pushes to `main`
- Resolve all comments before merging

## Backend Development

- Follow PEP 8 with ruff
- Use type hints everywhere
- Write docstrings for public functions
- Keep functions small and focused
- Add tests for new features

## Frontend Development

- Use TypeScript
- Follow ESLint rules
- Write component tests with Vitest
- Keep components reusable and stateless

## Taxonomy

- Edit `taxonomy.json` at repository root
- Ensure minimum 40 entries across 6 domains:
  - Web Security
  - Network Security
  - DFIR
  - SOC/SIEM
  - Threat Hunting
  - Malware/Reverse Engineering
- Run validation script after changes

## NLP Pipeline

- Test spaCy extraction with sample CVs
- Verify skill confidence scores
- Handle edge cases (missing data, ambiguous skills)
