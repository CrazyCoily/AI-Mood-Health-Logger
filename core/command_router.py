from tool_ai_router import classify_event, generate_personality_reply
from memory import save_event, load_logs

def handle_command(cmd: str, args: str):
    if cmd == "log":
        classification = classify_event(args)
        save_event(args, classification)
        return f"Logged: {args} → {classification}"

    elif cmd == "view":
        logs = load_logs()
        return "\n".join([f"{l['timestamp']} - {l['event']} ({l['classification']})" for l in logs])

    else:
        return "Unknown command. Use: log <event> | view"
