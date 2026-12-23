# AI Resume Analyzer

Compare a resume against a job description and instantly see skill match score, matched skills, missing skills, extra strengths, and improvement suggestions.

## Features
- Paste resume text or upload PDF/TXT
- Skill extraction with alias handling (JS → JavaScript, Node → Node.js)
- Match score + missing-skill detection
- Actionable suggestions
- FastAPI backend + React (Vite) frontend

## Run locally
Backend:
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
Frontend:
```bash
cd frontend
npm install
npm run dev
```

## Tech stack
React, Vite, FastAPI, Python, PyPDF2

## Roadmap
- [ ] LLM-powered bullet-point rewriting
- [ ] ATS keyword density check
- [ ] Save analysis history
- [ ] Deploy frontend + backend
