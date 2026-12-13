import os

NOTE = "Morning, love — I asked the mirror who's the prettiest, and it just pointed at your toothbrush."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
