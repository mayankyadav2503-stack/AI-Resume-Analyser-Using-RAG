def generate_answer(context, query):
    if not context.strip():
        return f"No resume content was found. Please upload a PDF resume and try again. Query: {query}"

    lines = [line.strip() for line in context.splitlines() if line.strip()]
    preview = " ".join(lines[:5])

    if any(keyword in query.lower() for keyword in ["skill", "skills", "technology", "tech"]):
        return f"From the uploaded resume, the visible skills appear to include technical terms such as: {preview[:700]}"

    if any(keyword in query.lower() for keyword in ["experience", "job", "work", "company"]):
        return f"The resume content mentions work-related experience and roles. A short excerpt is: {preview[:700]}"

    return f"Based on the uploaded resume, the key details appear to be: {preview[:700]}"