"""Loading screen tip for real life: one deterministic line."""

import os

LINE = "Tip: fold laundry while it's warm, or the chair will claim it, name it, and start charging it rent."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    try:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
