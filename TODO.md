# TODO — PWNDORA Career Mapper

> Tasks organized by development phase and team role.
> Track: T-01 CIPL — Career Intelligence & Personalized Learning
> Competition: BrewingSec CyberDev Summit 2026

---

## Phase 1 — Foundation

*Repository, Documentation, Taxonomy Design*

### Shrovan (Backend Architect)

- [ ] Set up repository structure & branch protection rules
- [ ] Configure CI/CD pipelines (GitHub Actions): lint, typecheck, test
- [ ] Finalize backend directory layout and module conventions
- [ ] Create `.env.example` with all required variables
- [ ] Set up Docker Compose with hot-reload volumes
- [ ] Write `Dockerfile` for backend (Python 3.12 slim)
- [ ] Write `Dockerfile` for frontend (Node multi-stage)

### Jaishree (Backend Developer)

- [ ] Design and implement `taxonomy.json` schema:
  - [ ] Web Security domain (8+ entries)
  - [ ] Network Security domain (8+ entries)
  - [ ] DFIR domain (8+ entries)
  - [ ] SOC/SIEM domain (8+ entries)
  - [ ] Threat Hunting domain (8+ entries)
  - [ ] Malware/Reverse Engineering domain (8+ entries)
- [ ] Implement taxonomy loader to read and validate JSON
- [ ] Write taxonomy validation script

### Darshan (NLP/ML Engineer)

- [ ] Set up spaCy NER pipeline with `en_core_web_sm` model
- [ ] Design cybersecurity entity recognition patterns
- [ ] Create skill extraction test fixtures (sample CVs)
- [ ] Write NLP extraction accuracy benchmarks

### Athira (Frontend Engineer)

- [ ] Scaffold React project with Vite
- [ ] Set up Tailwind theme aligned with PWNDORA branding
- [ ] Create shared UI primitives: Button, Input, Card, Badge, Modal
- [ ] Set up path aliases (`@/components`, `@/lib`, etc.)
- [ ] Configure Vitest with test utilities

---

## Phase 2 — Backend Core

*CV Parser, Skill Mapper, Path Generator*

### Shrovan (Backend Architect)

- [ ] Create `app/main.py` — FastAPI app factory with CORS, middleware, exception handlers
- [ ] Implement JWT authentication module:
  - [ ] Token creation and validation
  - [ ] Auth middleware
  - [ ] Protected route decorators
- [ ] Implement Pydantic schemas:
  - [ ] `CVParseRequest` / `CVParseResponse`
  - [ ] `LearnerPathRequest` / `LearnerPathResponse`
  - [ ] `HealthResponse`
- [ ] Wire up router registration in `app/main.py`

### Jaishree (Backend Developer)

- [ ] Implement `CVParser`:
  - [ ] PDF parsing with PyMuPDF
  - [ ] DOCX parsing with python-docx
  - [ ] Text extraction and preprocessing
  - [ ] File validation (size, type)
- [ ] Implement `SkillMapper`:
  - [ ] Extract skills from parsed CV text
  - [ ] Match skills against taxonomy.json
  - [ ] Calculate domain proficiency scores
  - [ ] Map certifications to domains
- [ ] Implement `PathGenerator`:
  - [ ] 4-tier classification: Skip, Foundation, Primary Path, Stretch
  - [ ] Skill dependency resolution
  - [ ] Estimated hours calculation
  - [ ] Target role identification

### Darshan (NLP/ML Engineer)

- [ ] Build spaCy NER custom pipeline for cybersecurity entities:
  - [ ] Technical skills (Splunk, Wireshark, Nmap, etc.)
  - [ ] Certifications (CEH, OSCP, GCFA, etc.)
  - [ ] Job titles (SOC Analyst, Penetration Tester, etc.)
  - [ ] Experience duration extraction
- [ ] Implement skill confidence scoring
- [ ] Handle edge cases: missing data, ambiguous skills, nested experience
- [ ] Write NLP unit tests with fixture CVs

### Athira (Frontend Engineer)

- [ ] Build CV Upload page (`/upload`)
  - [ ] File drag-and-drop zone
  - [ ] Upload progress indicator
  - [ ] File type validation (PDF/DOCX only)
  - [ ] Manual skill entry fallback
- [ ] Build Radar Chart component using Recharts
  - [ ] 6-domain spider chart
  - [ ] Interactive tooltips
  - [ ] Responsive sizing

---

## Phase 3 — API & Integration

*Route Handlers, Frontend-Backend Wiring, Dashboard*

### Shrovan (Backend Architect)

- [ ] Implement API route handlers:
  - [ ] `POST /api/parse-cv` — CV parsing endpoint
  - [ ] `GET /api/learner-path/{user_id}` — Learning path retrieval
  - [ ] `GET /health` — Health check
  - [ ] `POST /api/auth/token` — JWT token generation
- [ ] Add request rate limiting & input validation
- [ ] Add structured logging middleware
- [ ] Implement CORS for frontend integration

### Jaishree (Backend Developer)

- [ ] Write backend unit tests:
  - [ ] CV parser tests (sample PDF/DOCX fixtures)
  - [ ] Skill mapper tests (taxonomy matching)
  - [ ] Path generator tests (4-tier classification)
  - [ ] Taxonomy loader tests
- [ ] Write backend integration tests:
  - [ ] API endpoint tests (using TestClient)
  - [ ] End-to-end CV parsing flow

### Darshan (NLP/ML Engineer)

- [ ] Write NLP service unit tests:
  - [ ] Skill extraction accuracy
  - [ ] Certification recognition
  - [ ] Experience duration parsing
  - [ ] Edge case handling
- [ ] Optimize spaCy pipeline performance
- [ ] Add fallback patterns for unrecognized skills
- [ ] Document NLP extraction logic

### Athira (Frontend Engineer)

- [ ] Build Dashboard page (`/dashboard`)
  - [ ] Radar chart integration
  - [ ] Learner profile summary
  - [ ] Target role display
  - [ ] Quick action cards
- [ ] Build Learning Path page (`/path`)
  - [ ] 4-tier path display (Skip/Foundation/Primary/Stretch)
  - [ ] Lab cards with estimated hours
  - [ ] Skill gap visualization
- [ ] Connect all frontend pages to backend API
- [ ] Write frontend component tests

---

## Phase 4 — Polish & Deploy

*Testing, Optimization, Deployment*

### Shrovan (Backend Architect)

- [ ] Set up docker-compose full-stack deployment
- [ ] Add health check endpoints for container orchestration
- [ ] Configure secrets in deployment environment
- [ ] Optimize API response times
- [ ] Add request/response logging

### Jaishree (Backend Developer)

- [ ] Performance optimize taxonomy queries
- [ ] Error handling refinement (structured error responses)
- [ ] Finalize data models for production
- [ ] Generate API documentation via FastAPI auto-docs

### Darshan (NLP/ML Engineer)

- [ ] Tune NLP extraction based on test results
- [ ] Optimize spaCy pipeline for speed (<30s target)
- [ ] Add comprehensive error handling for malformed CVs
- [ ] Document taxonomy mapping strategy

### Athira (Frontend Engineer)

- [ ] Responsive design pass (mobile, tablet, desktop)
- [ ] Loading states & skeleton screens
- [ ] Error boundaries & fallback UI
- [ ] Accessibility audit (keyboard nav, aria labels, contrast)
- [ ] Performance audit (bundle size, lazy loading)

---

## Phase 5 — Launch

*BrewingSec CyberDev Summit 2026 Demo*

### Shrovan

- [ ] Final security review (env vars, JWT keys, input sanitization)
- [ ] Update LICENSE, SECURITY.md, CONTRIBUTING.md
- [ ] Tag release `v1.0.0`
- [ ] Prepare docker-compose deployment script

### Jaishree

- [ ] Verify taxonomy.json covers all 6 domains (40+ entries)
- [ ] Run full test suite & fix any failures
- [ ] Generate API documentation via FastAPI auto-docs
- [ ] Prepare sample CVs for demo

### Darshan

- [ ] Demo script: Upload CV → Extract Skills → Show Mapping
- [ ] Prepare NLP extraction examples for presentation
- [ ] Verify <30s processing time target
- [ ] Final NLP pipeline freeze

### Athira

- [ ] Final UI polish pass
- [ ] Demo walkthrough video / screenshots
- [ ] Deploy frontend
- [ ] Prepare radar chart visualization examples

---

## Judging Criteria Alignment

| Criteria | Our Approach |
|----------|-------------|
| CV Parsing Accuracy | spaCy NER + PyMuPDF/python-docx |
| Taxonomy Completeness | 40+ entries across 6 domains |
| Path Personalization | 4-tier model (Skip/Foundation/Primary/Stretch) |
| Working PoC Demo | End-to-end: Upload → Extract → Radar → Path |
| Dashboard UX | React + Recharts radar chart |
| PWNDORA API Fit | REST endpoints for platform consumption |

---

## Future Versions (Post-Hackathon)

### V2 — Enhanced Intelligence

- [ ] GitHub repository analysis
- [ ] Certification cost/timeline planner
- [ ] Progress tracking & roadmap persistence

### V3 — Advanced Analytics

- [ ] Real-time job market skill demand
- [ ] AI-powered mock interviews
- [ ] Learning pattern optimization

### V4 — Enterprise

- [ ] University batch student tracking
- [ ] Team upskilling management
- [ ] Recruiter candidate verification
