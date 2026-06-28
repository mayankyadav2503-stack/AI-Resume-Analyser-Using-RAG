from langchain_community.vectoredbs import FAISS

def create_vectorstore(chunks, embeddings):

    vector_db = FAISS.from_documents(chunks, embeddings).save_local("vector-store")

    return vector_db