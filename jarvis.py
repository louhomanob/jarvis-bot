REPLIES = {
    "hello": "Good evening, sir.",
    "status": "All systems operational.",
}

if __name__ == "__main__":
    while (line := input("> ").strip().lower()) != "bye":
        print(REPLIES.get(line, "I am afraid I do not understand, sir."))
