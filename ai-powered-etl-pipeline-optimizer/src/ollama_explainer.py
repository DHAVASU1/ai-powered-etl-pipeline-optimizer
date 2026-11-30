import requests

def explain_with_ollama(metrics: dict, recommendations: list[dict], model: str = "llama3.2") -> str:
    prompt = (
        "You are a careful data engineering assistant. Explain this ETL run using only the supplied facts. "
        "Separate observed facts from possible causes. Do not claim a root cause without evidence. "
        "Give 3 practical investigation steps.\n\n"
        f"Metrics: {metrics}\nRecommendations: {recommendations}"
    )
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False},
        timeout=120
    )
    response.raise_for_status()
    return response.json().get("response", "")
