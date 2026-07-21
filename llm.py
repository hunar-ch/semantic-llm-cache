import ollama

def call_llm(query, model="llama3.2:1b"):
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": query}]
    )
    return response["message"]["content"]