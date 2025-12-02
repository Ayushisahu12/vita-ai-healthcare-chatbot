from chatbot import VitaAIChatbot

BANNER = r"""
========================================
         Vita AI - Health Assistant
========================================
⚠️  Educational Demo Only
    - Not a doctor
    - Not for emergencies
    - For real medical issues, consult a professional
========================================
"""


def main():
    bot = VitaAIChatbot()
    print(BANNER)
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Vita AI: Thank you for chatting. Please take care and consult a doctor for real issues.")
            break

        if not user_input:
            continue

        response = bot.get_response(user_input)
        print(f"\nVita AI: {response}\n")


if __name__ == "__main__":
    main()
