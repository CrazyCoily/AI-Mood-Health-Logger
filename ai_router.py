# ai_router.py
import subprocess
import json

def query_ollama(prompt: str, model: str = "llama3") -> str:
    """
    Send a prompt to Ollama (local LLM) and return the response as string.
    """
    try:
        result = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode("utf-8"),
            capture_output=True,
            check=True
        )
        return result.stdout.decode("utf-8").strip()
    except Exception as e:
        return f"Error querying Ollama: {e}"


def classify_event(event: str) -> str:
    """
    Classify an event as 'good' or 'bad' for long-term focus and discipline.
    """
    system_prompt = (
        "You are an AI that classifies activities based on whether they "
        "help or hurt long-term focus and discipline. Respond only with 'good' or 'bad'."
    )
    user_prompt = f"Event: {event}\nClassification:"

    response = query_ollama(f"{system_prompt}\n\n{user_prompt}")

    # Normalize result
    cleaned = response.lower().strip()
    if "good" in cleaned:
        return "good"
    elif "bad" in cleaned:
        return "bad"
    else:
        return "unknown"
    

if __name__ == "__main__":
    # quick test
    test_events = ["studied for 2 hours", "watched TikTok for 3 hours", "went to gym"]
    for e in test_events:
        print(f"{e} → {classify_event(e)}")
