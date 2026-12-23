import os

LINES = [
    "Hey, I found your blue mug behind my winter coats today, and I wish I'd said stay for coffee that last morning instead of pretending I was already late.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
