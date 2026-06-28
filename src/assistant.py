from typing import Dict, List


def assistant_reply(analysis: Dict[str, object], query: str) -> Dict[str, object]:
    text = query.strip().lower()
    missing_skills = analysis.get("missing_skills", [])
    recommendations = analysis.get("recommendations", [])
    target_role = analysis.get("target_role", "").strip()
    skills = analysis.get("skills", [])

    if not text:
        return {
            "title": "AI Assistant",
            "response": "Ask me a question about your resume, target role, or skills and I will provide advice.",
            "bullets": [],
        }

    if any(term in text for term in ["skill", "add", "learn", "develop", "recommend skill", "recommend skills"]):
        advice = (
            f"Based on your target role{(' ' + target_role) if target_role else ''}, the strongest additional skills to add are: "
            f"{', '.join(missing_skills) if missing_skills else 'communication, teamwork, and problem solving'}.")
        return {"title": "Skill Improvement", "response": advice, "bullets": missing_skills}

    if any(term in text for term in ["improve", "improvement", "make stronger", "better", "strengthen"]):
        bullets = recommendations + ([f"Add skills: {', '.join(missing_skills)}."] if missing_skills else [])
        return {
            "title": "Improvement Recommendations",
            "response": "Here are the top areas to improve in your resume:",
            "bullets": bullets,
        }

    if any(term in text for term in ["interview", "prep", "prepare", "questions"]):
        return {
            "title": "Interview Preparation",
            "response": "Focus on your most quantifiable achievements, your role-specific skills, and how you solved problems.",
            "bullets": [
                "Prepare STAR stories for 2-3 major projects.",
                "Highlight measurable outcomes, such as revenue impact or efficiency gains.",
                "Practice explaining how your skills align with the target role.",
            ],
        }

    if any(term in text for term in ["summary", "review", "score", "analysis"]):
        return {
            "title": "Resume Review",
            "response": (
                f"Your resume currently has an ATS score of {analysis.get('ats_score', 0)}% and a role match of {analysis.get('job_match', 0)}%. "
                f"The detected skills are: {', '.join(skills[:8]) or 'none detected'}.")
            ,
            "bullets": [
                f"Sections detected: {', '.join([k for k,v in analysis['sections'].items() if v]) or 'None detected'}.",
                f"Missing skills: {', '.join(missing_skills) if missing_skills else 'None'}.",
            ],
        }

    # default fallback
    return {
        "title": "AI Assistant",
        "response": "I recommend focusing on skills, role alignment, and clear achievement statements. Ask me for specific advice on skills, improvements, or interview prep.",
        "bullets": [
            f"Target role: {target_role or 'Not specified'}",
            f"ATS score: {analysis.get('ats_score', 0)}%",
            f"Role match: {analysis.get('job_match', 0)}%",
        ],
    }
