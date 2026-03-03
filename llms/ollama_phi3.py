def generate_with_phi3(context, question):
    try:
        import ollama
    except ImportError as e:
        raise ImportError(
            "ollama is required to use Phi3 LLM. "
            "Install it with `pip install ollama`"
        ) from e
    
    prompt = f"""Context:
{context}

Question: {question}

Answer concisely:"""

    response = ollama.generate(model="phi3", prompt=prompt)
    return response["response"].strip()
