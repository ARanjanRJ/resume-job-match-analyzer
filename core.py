import re

COMMON_SKILLS = [
    "python", "sql", "excel", "autocad", "revit", "staad pro", "tekla", "bim",
    "navisworks", "javascript", "html", "css", "streamlit", "pandas",
    "machine learning", "llm", "api", "project management", "quantity surveying",
    "structural design", "rcc", "steel design", "etabs", "primavera", "power bi",
    "communication", "teamwork"
]

def extract_skills(text: str) -> list[str]:
    """Return known skills appearing as whole phrases in text."""
    normalized = re.sub(r"\s+", " ", text.lower())
    found = set()
    for skill in COMMON_SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.add(skill)
    return sorted(found)

def compare_resume_to_job(resume_text: str, job_text: str) -> dict:
    """Compare detected job-description skills with resume skills."""
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_text))
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    score = round(100 * len(matched) / len(job_skills), 1) if job_skills else 0.0
    return {"score": score, "matched": matched, "missing": missing,
            "resume_skills": sorted(resume_skills), "job_skills": sorted(job_skills)}
