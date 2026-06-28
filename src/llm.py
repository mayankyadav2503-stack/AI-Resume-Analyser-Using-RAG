from transformers import  pipeline

generator = pipeline("text-generation", model="google/flan-t5-base", device=0)
# generator = pipeline("text2text-generation", model="google/flan-t5-base", device=0)

def generate_answer(context, query):
    
    prompt = f"""
9
    context:
    {context}

    questions:
    {query}

    Answer:
    """

    response = generator(prompt, max_new_tokens=250)
 
    return response[0]['generated_text']