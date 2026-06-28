import re
from typing import Dict, List

COMMON_SKILLS = [
    "python",
    "java",
    "javascript",
    "typescript",
    "react",
    "node",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "aws",
    "azure",
    "docker",
    "kubernetes",
    "git",
    "linux",
    "machine learning",
    "artificial intelligence",
    "nlp",
    "data analysis",
    "pandas",
    "numpy",
    "tableau",
    "power bi",
    "excel",
    "spark",
    "hadoop",
    "api",
    "rest",
    "microservices",
    "testing",
    "agile",
    "scrum",
    "leadership",
    "communication",
    "problem solving",
]

SECTION_HINTS = {
    "summary": ["summary", "profile", "about me", "objective"],
    "skills": ["skills", "technical skills", "core competencies"],
    "experience": ["experience", "work history", "employment", "professional experience"],
    "education": ["education", "academic background", "qualifications"],
    "projects": ["projects", "portfolio"],
}

ROLE_SKILL_MAP = {
    "data scientist": ["python", "machine learning", "statistics", "pandas", "numpy", "sql", "data visualization", "modeling"],
    "software engineer": ["python", "java", "c++", "git", "microservices", "rest api", "docker", "kubernetes"],
    "product manager": ["roadmap", "stakeholder", "requirements", "analytics", "agile", "communication"],
    "data analyst": ["sql", "excel", "tableau", "power bi", "python", "data visualization", "reporting"],
    "frontend": ["javascript", "react", "typescript", "css", "html", "responsive design"],
    "backend": ["python", "node", "sql", "api", "microservices", "docker", "cloud"],
}


def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def extract_contact_info(text: str) -> Dict[str, str]:
    email = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    phone = re.search(r"(?:\+\d{1,3}[-.\s]?)?(?:\d{3}[-.\s]?){2}\d{4}", text)
    return {
        "email": email.group(0) if email else "Not found",
        "phone": phone.group(0) if phone else "Not found",
    }


def find_sections(text: str) -> Dict[str, bool]:
    lines = [line.strip().lower() for line in text.splitlines() if line.strip()]
    return {section: any(any(hint in line for hint in hints) for line in lines) for section, hints in SECTION_HINTS.items()}


def find_skills(text: str) -> List[str]:
    lower_text = text.lower()
    found = [skill for skill in COMMON_SKILLS if skill.lower() in lower_text]
    return sorted(set(found), key=lambda x: COMMON_SKILLS.index(x))


def summarize_experience(text: str) -> List[str]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    candidates = []
    for line in lines:
        lowered = line.lower()
        if re.search(r"\b(years?|yrs?|months?)\b", lowered) or re.search(
            r"\b(developer|engineer|analyst|manager|intern|specialist|consultant|lead|scientist|designer)\b",
            lowered,
        ):
            candidates.append(line)
    return candidates[:8]


def calculate_ats_score(text: str, sections: Dict[str, bool], skills: List[str], contact: Dict[str, str]) -> int:
    score = 40
    score += 8 * sum(1 for present in sections.values() if present)
    score += 10 if contact["email"] != "Not found" else 0
    score += 10 if contact["phone"] != "Not found" else 0
    score += min(20, len(skills) * 2)
    return min(100, score)


def calculate_job_match(text: str, target_role: str) -> int:
    if not target_role.strip():
        return 0
    resume_tokens = set(re.findall(r"[a-z0-9+#.]+", text.lower()))
    role_tokens = set(re.findall(r"[a-z0-9+#.]+", target_role.lower()))
    if not role_tokens:
        return 0
    overlap = resume_tokens & role_tokens
    score = round((len(overlap) / len(role_tokens)) * 100)
    return min(100, score)


def get_role_recommendations(target_role: str) -> List[str]:
    normalized = target_role.lower()
    for key, skills in ROLE_SKILL_MAP.items():
        if key in normalized or any(word in normalized for word in key.split()):
            return skills
    return ["communication", "problem solving", "teamwork", "adaptability"]


def suggest_additional_skills(skills: List[str], target_role: str) -> List[str]:
    recommended = get_role_recommendations(target_role)
    missing = [skill for skill in recommended if skill not in skills]
    return missing[:8]


def build_recommendations(sections: Dict[str, bool], skills: List[str], ats_score: int, target_role: str) -> List[str]:
    recommendations = []
    if not sections["summary"]:
        recommendations.append("Add a concise professional summary at the top of the resume.")
    if not sections["skills"]:
        recommendations.append("Create a dedicated skills section with clear technical and soft skills.")
    if not sections["experience"]:
        recommendations.append("Highlight your work history with measurable achievements and durations.")
    if not sections["education"]:
        recommendations.append("Include education and certifications to strengthen credibility.")
    if ats_score < 80:
        recommendations.append("Simplify formatting and use standard headings so applicant tracking systems can read your resume.")
    if target_role.strip():
        recommendations.append(f"Include bullet points that match the responsibilities of {target_role}.")
    if len(skills) < 5:
        recommendations.append("Add more role-relevant keywords so your resume matches modern search filters.")
    return recommendations[:6]


def analyze_resume(text: str, target_role: str = "") -> Dict[str, object]:
    cleaned = clean_text(text)
    word_count = len(cleaned.split())
    contact = extract_contact_info(cleaned)
    sections = find_sections(cleaned)
    skills = find_skills(cleaned)
    experience = summarize_experience(cleaned)
    ats_score = calculate_ats_score(cleaned, sections, skills, contact)
    job_match = calculate_job_match(cleaned, target_role)
    recommendations = build_recommendations(sections, skills, ats_score, target_role)
    missing_skills = suggest_additional_skills(skills, target_role)

    return {
        "word_count": word_count,
        "estimated_pages": max(1, round(word_count / 500)),
        "contact": contact,
        "sections": sections,
        "skills": skills[:20],
        "experience": experience,
        "ats_score": ats_score,
        "job_match": job_match,
        "recommendations": recommendations,
        "missing_skills": missing_skills,
        "target_role": target_role,
    }


def generate_recruiter_summary(analysis: Dict[str, object]) -> str:
    skills = ", ".join(analysis.get("skills", [])[:8]) or "core professional strengths"
    target_role = analysis.get("target_role", "").strip()
    role_summary = f" for a {target_role}" if target_role else ""
    return (
        f"Candidate resume analysis{role_summary}: ATS score {analysis.get('ats_score', 0)}%, role match {analysis.get('job_match', 0)}%. "
        f"Top skills include {skills}. "
        f"Next improvements: {'. '.join(analysis.get('recommendations', [])[:3])}."
    )


def quick_review(analysis: Dict[str, object]) -> List[str]:
    bullets = [
        f"ATS score: {analysis['ats_score']}%",
        f"Role match: {analysis['job_match']}%",
        f"Estimated pages: {analysis['estimated_pages']}",
    ]
    if analysis["contact"]["email"] == "Not found":
        bullets.append("No email address was detected.")
    if analysis["contact"]["phone"] == "Not found":
        bullets.append("No phone number was detected.")
    if not analysis["skills"]:
        bullets.append("No skills section was detected.")
    return bullets


def detailed_insights(analysis: Dict[str, object]) -> List[str]:
    details = [
        f"Detected sections: {', '.join([k for k, v in analysis['sections'].items() if v]) or 'none detected' }.",
        f"Detected skills: {', '.join(analysis['skills'][:10]) or 'No skills found.'}",
        f"Experience excerpts: {analysis['experience'][:3] or ['No strong experience lines found.']}",
    ]
    if analysis["missing_skills"]:
        details.append(f"Recommended skills to add: {', '.join(analysis['missing_skills'])}.")
    return details


def interview_prep_tips(analysis: Dict[str, object]) -> List[str]:
    tips = [
        "Prepare one strong achievement story from your top experience.",
        "Use metrics and results to describe your impact.",
    ]
    if analysis['job_match'] < 50:
        tips.append("Practice explaining how your skills relate to the desired role.")
    if analysis['sections']['summary']:
        tips.append("Review your summary to make sure it aligns with the job requirements.")
    return tips


def improvement_agent(analysis: Dict[str, object]) -> Dict[str, object]:
    missing_skills = analysis.get("missing_skills", [])
    recommendations = analysis.get("recommendations", [])
    return {
        "headline": "AI Agent Recommendations",
        "summary": generate_recruiter_summary(analysis),
        "improvement_bullets": recommendations + ([f"Add these skills: {', '.join(missing_skills)}."] if missing_skills else []),
    }
