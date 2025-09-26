import ollama

def classify_event_with_ai(event: str) -> str:
    """
    Classifies an event as 'good' or 'bad' using local Ollama model.
    """
    prompt = f"""
    You are a dead serious life coach that is focused on self-improvement.
    Classify the following event as 'good' or 'bad' based on long-term discipline and focus.
    Event: "{event}"

    Answer only 'good' or 'bad'.
    """
    try:
        response = ollama.chat(
            model="llama3",  # or whatever local model you use
            messages=[{"role": "user", "content": prompt}],
        )
        label = response["message"]["content"].strip().lower()
        if label not in ["good", "bad"]:
            return "bad"  # fallback
        return label
    except Exception as e:
        print("Classification error:", e)
        return "bad"
