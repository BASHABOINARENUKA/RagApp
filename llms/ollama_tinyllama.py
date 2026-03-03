def generate_with_tinyllama(context, question):
    try:
        import ollama
    except ImportError as e:
        raise ImportError(
            "ollama is required to use TinyLlama LLM. "
            "Install it with `pip install ollama`"
        ) from e
    
    prompt = f"""Context:
{context}

Question: {question}

Answer concisely:"""

    response = ollama.generate(model="tinyllama", prompt=prompt)
    return response["response"].strip()
