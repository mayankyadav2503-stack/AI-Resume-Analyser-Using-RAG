import streamlit as st

from src.document_loader import load_pdf
from src.chunking import create_chunks
from src.embedding import get_embeddings
from src.vectordb import create_vectorstore
from src.retriever import retrieve_documents
from src.llm import generate_answer

st.titlle("AI Resume Analyser")

uploaded_file = st.file_uploader("upload file", type = ["pdf"])

if uploaded_file:

    with open(uploaded_file.name, "wb") as f:
        f.write(uploaded_file.getbuffer())

        docs = load_pdf(uploaded_file.name)

        chunks = create_chunks(docs)

        embedding = get_embeddings()

        create_vectorstore(chunks, embedding)

        st.success("File uploaded and processed successfully!")

        query = st.text_area("Enter your query here:") 

        if query:

            retrieve_docs = retrieve_documents(vector_db, query)

            context = "\n".join([doc.page_content for doc in retrieve_docs])

            answer = generate_answer(context, query)

            st.subheader("Answer:")

            st.write(answer)

            st.subheader("sources")

            for doc in retrieve_docs:
                st.write(doc.content[":300"])
                st.write("---")
                


