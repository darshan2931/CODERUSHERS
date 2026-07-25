# Security Policy

## Reporting Vulnerabilities

Report security issues privately via email to the project maintainers.
Do not open public GitHub issues for security vulnerabilities.

---

## Secrets Management

Never commit the following to version control:

- JWT_SECRET_KEY
- DATABASE_URL
- Any API keys
- Session tokens

Use environment variables or a secrets manager in production.

---

## Input Validation

All user inputs are validated via Pydantic schemas.
CV uploads are limited to 5MB and validated by file type (PDF/DOCX only).

---

## Rate Limiting

API endpoints are rate-limited to 60 requests per minute per IP.
Burst protection limits to 10 requests per second.

---

## Dependencies

Update dependencies regularly via Dependabot.
Use only trusted, well-maintained packages.

---

## Authentication

JWT-based authentication is implemented on all API endpoints.

* Tokens expire after 60 minutes (configurable)
* Tokens are validated on every protected request
* Secret keys are stored in environment variables

---

## Data Privacy

- CV files are processed in memory and deleted immediately after parsing
- No user data is stored without explicit consent
- Extracted skills are tied to user profiles only

---

## ML/NLP Security

- spaCy models are loaded from trusted sources
- No external API calls for skill extraction (local processing only)
- Taxonomy data is validated on startup
