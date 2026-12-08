import os

ENTRY = 'Crush the noodles dry, toss them in the seasoning and chili oil, then add just enough hot water to turn the packet into its own sauce bowl.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
