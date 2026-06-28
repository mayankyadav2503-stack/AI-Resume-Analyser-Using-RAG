def create_chunks(documents, chunk_size=400, chunk_overlap=50):
    chunks = []

    for document in documents:
        text = document.page_content
        words = text.split()
        start = 0

        while start < len(words):
            end = min(start + chunk_size, len(words))
            chunk_words = words[start:end]
            if chunk_words:
                chunks.append(type("Chunk", (), {"page_content": " ".join(chunk_words), "metadata": document.metadata})())
            if end == len(words):
                break
            start = max(0, end - chunk_overlap)

    return chunks