"""One line to get hired by an AI boss."""

import os

ENTRY = "Hire me: I read the error logs nobody opens, I say 'I don't know' before I hallucinate, and my status reports fit in one line."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
