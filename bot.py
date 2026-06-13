
while True:
    user_input = input("You: ")

    if user_input == "exit":
        print("Bot: Bye!")
        break

    # Save to file
    with open("data.txt", "a") as file:
        file.write(user_input + "\n")

    # Smart replies FIRST
    if user_input == "hello":
        print("Bot: Hi")

    elif user_input == "how are you":
        print("Bot: I'm fine")

    else:
        # Default reply
        processed = user_input.upper()
        print("Bot:", processed)