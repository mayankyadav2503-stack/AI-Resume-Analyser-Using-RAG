import re


def retrieve_documents(vector_db, query):
    query_terms = [term.lower() for term in re.findall(r"\w+", query)]
    scored_chunks = []

    for chunk in vector_db:
        text = chunk.page_content.lower()
        score = sum(1 for term in query_terms if term in text)
        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(reverse=True)
    return [chunk for _, chunk in scored_chunks[:5]]