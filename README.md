# PWNDORA Career Mapper

> **Track T-01 CIPL — Career Intelligence & Personalized Learning | BrewingSec CyberDev Summit 2026**

**Status: Hackathon Submission**

A CV-powered learning path engine that parses resumes using NLP, extracts cybersecurity skills, and generates personalized PWNDORA lab sequences in under 30 seconds.

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green.svg)]()
[![React](https://img.shields.io/badge/React-18-61DAFB.svg)]()
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)]()

---

# Table of Contents

1. Project Overview
2. Problem Statement
3. Solution
4. Features
5. Demo
6. System Architecture
7. Technology Stack
8. Repository Structure
9. Team & Responsibilities
10. Project Modules
11. Skill Taxonomy
12. API Endpoints
13. Installation
14. Configuration
15. Running the Project
16. Testing
17. Deployment
18. Security
19. Contributing
20. License

---

# Project Overview

PWNDORA Career Mapper is an intelligent career guidance feature designed for the PWNDORA cybersecurity learning platform.

Instead of starting every learner at the same default point, this system analyzes a learner's CV/Resume, extracts cybersecurity-relevant skills using NLP, and maps them against a structured PWNDORA Skill Taxonomy to generate a prioritized, personalized learning path.

The system ensures experienced SOC analysts skip beginner labs while freshers receive structured foundation content — reducing drop-off and increasing engagement.

---

# Problem Statement

Every learner who creates a PWNDORA account begins at the same default onboarding point. An experienced SOC analyst wastes time on beginner labs, while a fresher is overwhelmed by advanced content — resulting in poor engagement, high drop-off, and low retention.

**Key challenges:**

* Which cybersecurity skills does the learner already possess?
* What skill gaps exist for their target role?
* Which labs should they skip vs. complete?
* What is their personalized learning path?
* How can we visualize their proficiency across domains?

---

# Solution

PWNDORA Career Mapper provides:

* **CV Parsing** — Extract skills, certifications, job titles, and experience from PDF/DOCX
* **ML Skill Mapping** — Map extracted skills against 40+ taxonomy entries across 6 domains
* **4-Tier Learning Path** — Skip, Foundation, Primary Path, Stretch
* **Radar Chart Visualization** — 6-domain proficiency spider chart
* **Learner Profile Dashboard** — Target role, estimated hours, lab sequence
* **PWNDORA Integration** — REST API for platform consumption

---

# Key Features

## CV Parsing

* PDF parsing with PyMuPDF
* DOCX parsing with python-docx
* NLP-powered skill extraction using spaCy
* Certification recognition (CEH, OSCP, GCFA, Splunk, etc.)
* Job title and experience extraction

## ML Skill Mapping

* Taxonomy-based skill matching
* 6-domain coverage: Web Security, Network Security, DFIR, SOC/SIEM, Threat Hunting, Malware/Reverse Engineering
* 40+ skill-to-lab-category mappings
* Deterministic output — same CV always produces same path

## 4-Tier Learning Path

* **Skip** — Skills already mastered
* **Foundation** — Basic skills to reinforce
* **Primary Path** — Core learning objectives
* **Stretch** — Advanced skills to aspire to

## Radar Chart Visualization

* 6-domain spider chart using Recharts
* Real-time proficiency visualization
* Interactive skill breakdown

## Learner Profile Dashboard

* Target role identification
* Estimated completion hours
* Prioritized lab sequence
* Skill gap analysis

---

# Demo

```mermaid
flowchart TD
    A[CV Upload] --> B[PDF/DOCX Parsing]
    B --> C[NLP Skill Extraction]
    C --> D[Taxonomy Mapping]
    D --> E[4-Tier Path Generation]
    E --> F[Radar Chart]
    E --> G[Lab Sequence]
    F --> H[Dashboard]
    G --> H
```

---

# System Architecture

```mermaid
flowchart TD
    subgraph Frontend
        FE[React + Vite]
        RC[Radar Chart - Recharts]
    end
    subgraph Backend
        API[FastAPI + JWT Auth]
        CP[CV Parser - spaCy/PyMuPDF/python-docx]
        SM[ML Skill Mapper]
        PG[Path Generator - 4-Tier]
    end
    subgraph Data
        TX[taxonomy.json - 40+ Entries]
        UP[(User Profiles)]
    end

    FE --> API
    API --> CP
    CP --> SM
    SM --> PG
    PG --> TX
    PG --> UP
    FE --> RC
```

---

# Technology Stack

## Frontend

* React 18
* Vite
* Recharts (Radar/Spider Chart)
* Tailwind CSS

## Backend

* FastAPI
* Python 3.12
* spaCy (NLP/NER)
* PyMuPDF (PDF parsing)
* python-docx (DOCX parsing)
* Pydantic (validation)

## Authentication

* JWT (JSON Web Tokens)
* python-jose
* passlib + bcrypt

## Infrastructure

* Docker
* docker-compose
* GitHub

---

# Repository Structure

```text
backend/
├── app/
│   ├── main.py              # FastAPI app entry
│   ├── api/
│   │   ├── parse_cv.py      # POST /api/parse-cv
│   │   └── learner_path.py  # GET /api/learner-path/{user_id}
│   ├── services/
│   │   ├── cv_parser.py     # PDF/DOCX parsing
│   │   ├── skill_mapper.py  # ML skill mapping
│   │   └── path_generator.py # 4-tier path engine
│   ├── models/
│   │   └── learner.py       # Data models
│   └── auth/
│       └── jwt_handler.py   # JWT authentication
├── tests/
├── requirements.txt
└── Dockerfile

frontend/
├── src/
│   ├── components/
│   │   ├── RadarChart.tsx
│   │   ├── CVUpload.tsx
│   │   └── PathDisplay.tsx
│   ├── pages/
│   │   ├── Dashboard.tsx
│   │   └── Upload.tsx
│   └── services/
│       └── api.ts
├── package.json
└── Dockerfile

taxonomy.json                 # 40+ skill entries, 6 domains
docker-compose.yml
.env.example
```

---

# Team

## Shrovan

**Role:** Backend Architect

**Responsibilities:**

* Backend Architecture
* API Design
* JWT Authentication
* Docker Configuration
* System Integration

---

## Jaishree

**Role:** Backend Developer

**Responsibilities:**

* CV Parser Implementation
* Taxonomy Loader
* Path Generator Engine
* Database Models

---

## Darshan

**Role:** NLP/ML Engineer

**Responsibilities:**

* spaCy NER Pipeline
* Skill Mapping Algorithm
* Taxonomy Design
* ML Testing

---

## Athira

**Role:** Frontend Engineer

**Responsibilities:**

* React Dashboard
* CV Upload Interface
* Radar Chart (Recharts)
* API Integration

---

# Project Modules

## Backend

* **CV Parser** — PDF/DOCX text extraction + NLP entity recognition
* **Skill Mapper** — Taxonomy-based skill matching
* **Path Generator** — 4-tier learning path creation
* **JWT Auth** — Token-based authentication

## Frontend

* **CV Upload** — Drag-and-drop file upload
* **Dashboard** — Radar chart + learner profile
* **Path Display** — 4-tier lab sequence view

## Data

* **taxonomy.json** — 40+ skill entries across 6 domains

---

# Skill Taxonomy

The `taxonomy.json` file contains 40+ skill-to-lab-category mappings across 6 cybersecurity domains:

| Domain | Example Skills |
|--------|---------------|
| Web Security | XSS, SQLi, CSRF, SSRF, Authentication Bypass |
| Network Security | Packet Analysis, Firewall Config, IDS/IPS, VPN |
| DFIR | Disk Forensics, Memory Analysis, Log Analysis, Incident Response |
| SOC/SIEM | Log Correlation, Alert Triage, Splunk, ELK Stack |
| Threat Hunting | IOC Analysis, MITRE ATT&CK, Behavioral Analysis |
| Malware/Reverse Engineering | Static Analysis, Dynamic Analysis, Assembly, YARA |

Each entry includes:

* Skill name and description
* Domain classification
* Difficulty tier
* Prerequisites
* Associated PWNDORA labs
* Estimated completion hours

---

# API Endpoints

## POST /api/parse-cv

Upload a CV/Resume and extract skills.

**Request:**

```http
POST /api/parse-cv
Content-Type: multipart/form-data
Authorization: Bearer <jwt_token>

file: resume.pdf
```

**Response:**

```json
{
  "user_id": "uuid",
  "skills": ["Splunk", "SIEM", "Log Analysis", "Incident Response"],
  "certifications": ["CEH", "Splunk Core Certified User"],
  "job_titles": ["SOC Analyst", "Security Analyst"],
  "experience_years": 3,
  "domains": {
    "Web Security": 0.6,
    "Network Security": 0.7,
    "DFIR": 0.8,
    "SOC/SIEM": 0.9,
    "Threat Hunting": 0.5,
    "Malware/Reverse Engineering": 0.3
  }
}
```

## GET /api/learner-path/{user_id}

Retrieve the personalized learning path for a user.

**Request:**

```http
GET /api/learner-path/{user_id}
Authorization: Bearer <jwt_token>
```

**Response:**

```json
{
  "user_id": "uuid",
  "target_role": "SOC Analyst",
  "total_hours": 120,
  "path": {
    "skip": ["Log Analysis Basics", "SIEM Introduction"],
    "foundation": ["Advanced Log Correlation", "Alert Triage Workflows"],
    "primary_path": ["Threat Hunting with MITRE ATT&CK", "Incident Response Playbooks"],
    "stretch": ["Advanced Malware Analysis", "Custom Detection Rules"]
  },
  "radar_chart": {
    "Web Security": 0.6,
    "Network Security": 0.7,
    "DFIR": 0.8,
    "SOC/SIEM": 0.9,
    "Threat Hunting": 0.5,
    "Malware/Reverse Engineering": 0.3
  }
}
```

---

# Installation

## Prerequisites

* Python 3.12
* Node.js 18+
* Docker & docker-compose

## Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

## Frontend

```bash
cd frontend
npm install
```

---

# Environment Variables

Copy `.env.example` to `.env` and configure:

```env
# JWT Configuration
JWT_SECRET=your-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRY_MINUTES=60

# Database (if using)
DATABASE_URL=sqlite:///./career_mapper.db

# Taxonomy
TAXONOMY_PATH=../taxonomy.json
```

---

# Running the Project

## Docker (Recommended)

```bash
docker-compose up --build
```

## Manual

**Backend:**

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Frontend:**

```bash
cd frontend
npm run dev
```

---

# Testing

## Backend Tests

```bash
cd backend
pytest tests/ -v
```

## Frontend Tests

```bash
cd frontend
npm test
```

## Test Coverage

* CV Parser — PDF and DOCX parsing accuracy
* Skill Mapper — Taxonomy matching correctness
* Path Generator — 4-tier path determinism
* API Endpoints — Request/response validation
* JWT Auth — Token creation and validation

---

# Deployment

## Full Stack (Docker)

```bash
docker-compose -f docker-compose.yml up -d
```

## Services

* **Backend** — FastAPI on port 8000
* **Frontend** — React on port 3000

---

# Security

* JWT authentication on all endpoints
* Environment variables for secrets
* Input validation via Pydantic
* File size limits on CV uploads
* No external API dependencies (local ML only)

Refer to `SECURITY.md` for additional details.

---

# Contributing

Please read `CONTRIBUTING.md` before submitting issues or pull requests.

---

# License

MIT License

See `LICENSE` for details.

---

# Acknowledgements

Built for the BrewingSec CyberDev Summit 2026 — Track T-01 CIPL. PWNDORA Career Mapper addresses the platform's largest personalization gap, reducing learner drop-off and increasing engagement through intelligent, CV-driven learning path generation.
