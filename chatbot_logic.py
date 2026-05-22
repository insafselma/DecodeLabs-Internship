## dictionary of responses
responses = {
    "hello": "Hello! How can I help you today?",
    "thank you": "Anytime! Feel free to ask whenever you need to.",
    "how are you": "I'm a bot, I hope YOU are doing well!:",
    "bye": "GoodBye!",
    "who are you":  " I am the DecodeBot, your AI assitant ",
    "yes": "alright! what can I do for you?",
    "no": " Okey then genuis !",
}
def sanitize(text: str) -> str:
    """Simple input sanitization: lowercase and strip surrounding whitespace."""
    return text.strip().lower()

if __name__ == "__main__":
    print ("Hello Human! Is there anything I can help you with?")
    while True:
        user_input = input("Ask me anything (type 'exit' to quit): ")
        clean = sanitize(user_input)
        if clean == "exit":
            print("GoodBye!")
            break

        # respond if we have a match, else default reply
        reply = responses.get(clean, "Sorry, I don't understand. Can you rephrase?")
        print(reply)



