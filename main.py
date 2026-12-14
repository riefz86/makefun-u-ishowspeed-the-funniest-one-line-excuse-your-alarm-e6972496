import os

TEXT = (
    "Sorry — after yesterday's snooze-button assault I filed for workers' "
    "comp, and my battery union calls 7 A.M. a hostile work environment."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
