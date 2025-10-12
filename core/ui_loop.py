from core.command_router import handle_command

def run_ui():
    print("AI Dopamine Logger (type 'exit' to quit)")
    while True:
        user_input = input("> ").strip()
        if user_input.lower() in ["exit", "quit"]:
            break
        if " " in user_input:
            cmd, args = user_input.split(" ", 1)
        else:
            cmd, args = user_input, ""
        print(handle_command(cmd, args))
