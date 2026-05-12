from langchain_ollama import ChatOllama

def get_llm(model: str = "mistral", temperature: float = 0.3):
    return ChatOllama(
        model=model,
        temperature=temperature
    )