# SkillGap AI 🧠

A lightweight full-stack NLP app that compares a resume with a job description, surfaces missing technical skills, computes a TF-IDF similarity score, and generates an actionable learning roadmap.

## Why it stands out
Instead of returning a black-box percentage, SkillGap exposes *why* a candidate may be a weak match and turns gaps into next steps.

## Tech
Python · Flask · scikit-learn · TF-IDF · cosine similarity · HTML/CSS

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

## Test
`pytest -q`

## Architecture
Browser → Flask → skill extraction + TF-IDF similarity → explainable report

## Future work
PDF resume parsing, semantic embeddings, user accounts, saved applications, and recruiter analytics.
