import re
from io import BytesIO
from typing import Dict, List, Union

from pypdf import PdfReader

SKILL_VOCABULARY = {
    "python",
    "java",
    "javascript",
    "typescript",
    "react",
    "node.js",
    "fastapi",
    "django",
    "flask",
    "mongodb",
    "sql",
    "machine learning",
    "deep learning",
    "nlp",
    "data analysis",
    "pandas",
    "numpy",
    "scikit-learn",
    "tailwind",
    "docker",
    "git",
    "html",
    "css",
}


def extract_text_from_pdf(content: bytes) -> str:
    reader = PdfReader(BytesIO(content))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def extract_section(text: str, heading: str) -> List[str]:
    pattern = rf"{heading}\s*(.*?)(?:\n[A-Z][A-Za-z ]+\n|\Z)"
    match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
    if not match:
        return []
    lines = [line.strip("•- ").strip() for line in match.group(1).splitlines()]
    return [line for line in lines if line]


def parse_resume(text: str) -> Dict[str, Union[List[str], str]]:
    normalized_text = " ".join(text.lower().split())
    found_skills = sorted([skill for skill in SKILL_VOCABULARY if skill in normalized_text])
    education = extract_section(text, "Education")
    projects = extract_section(text, "Projects")

    if not education:
        education = re.findall(r"(B\.?Tech|M\.?Tech|B\.?Sc|M\.?Sc|Bachelor|Master)[^\n]+", text, flags=re.IGNORECASE)

    if not projects:
        project_matches = re.findall(r"(?:Project|Built|Developed)\s*[:\-]?\s*([^\n]+)", text, flags=re.IGNORECASE)
        projects = project_matches[:5]

    return {
        "skills": found_skills,
        "education": education[:5],
        "projects": projects[:5],
        "raw_text": text[:5000],
    }
