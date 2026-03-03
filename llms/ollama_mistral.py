def generate_with_mistral(context, question):
    try:
        import ollama
    except ImportError as e:
        raise ImportError(
            "ollama is required to use Mistral LLM. "
            "Install it with `pip install ollama`"
        ) from e
    
    prompt = f"""Context:
{context}

Question: {question}

Answer concisely:"""

    response = ollama.generate(model="mistral", prompt=prompt)
    return response["response"].strip()
