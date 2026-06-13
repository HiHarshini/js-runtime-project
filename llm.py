import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def query_ollama(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]


def explain_code(code):
    prompt = f"Explain this JavaScript code simply:\n{code}"
    print("\n✅ Explanation:\n")
    print(query_ollama(prompt))


def explain_error(error):
    prompt = f"Explain this JavaScript error and suggest fix:\n{error}"
    print("\n⚠ Suggestion:\n")
    print(query_ollama(prompt))