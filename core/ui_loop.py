from core.command_router import handle_command

def run_ui():
    print("\n👋 Welcome to HeAIth.")
    print("\n🧠 Loading your memory...")
    while True:
        user_input = input("> ").strip()
        if user_input.lower() in ["exit", "quit"]:
            break
        if " " in user_input:
            cmd, args = user_input.split(" ", 1)
        else:
            cmd, args = user_input, ""
        print(handle_command(cmd, args))
