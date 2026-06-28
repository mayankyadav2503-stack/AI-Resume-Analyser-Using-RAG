def retrieve_documents(vector_db, query):

    retriever = vector_db.as_retriever(search_type = "similarity", search_kwargs = {"k": 5})

    docs = retriever.get_relevant_documents(query)

    return docs