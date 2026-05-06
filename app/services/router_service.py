def normalize_text(text: str) -> str:
    return (text or "").strip().lower()


def is_greeting(text: str) -> bool:
    normalized = normalize_text(text)

    greetings = {
        "hi",
        "hii",
        "hiii",
        "hello",
        "hey",
        "hy",
        "namaste",
        "jay bhavani",
    }

    return normalized in greetings