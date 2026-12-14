"""Entry for make.fun competition u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7: writes the entry text to /output/entry.txt."""
import os

TEXT = 'I set five alarms. My sleeping brain heard a drum solo, demanded an encore, and snoozed through all five.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
