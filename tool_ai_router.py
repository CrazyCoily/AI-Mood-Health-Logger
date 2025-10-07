import ollama

def classify_event(event: str):
    prompt = f"""
Classify this activity into one of:
- achievement
- craving
- resisted
- failure

Respond with ONLY the category name.

Event: "{event}"
"""
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"].strip().lower()

def generate_personality_reply(event: str, category: str):
    prompt = f"""
You are a blunt productivity coach with personality.
The user logged: "{event}"
The classification is: {category}

Reply in a short, natural way that fits the classification. 
- For achievement: congratulate + push forward
- For craving: call it out, encourage reset
- For resisted: praise discipline
- For failure: tough-love reminder

Keep it under 2 sentences.
"""
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"].strip()

# test
event = "watched TikTok for 2 hours"
category = classify_event(event)
reply = generate_personality_reply(event, category)

print(f"{event} → {category}\nBot: {reply}")
