import datetime
import os


DIARY_FILE = "diary.txt"


def main():
    try:
        # Create the diary before asking for an entry if it does not exist.
        if not os.path.exists(DIARY_FILE):
            with open(DIARY_FILE, "w", encoding="utf-8"):
                pass

        entry = input("Enter your diary entry: ")
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Append the timestamped entry so earlier entries are preserved.
        with open(DIARY_FILE, "a", encoding="utf-8") as diary:
            diary.write(f"{timestamp} - {entry}\n")

        # Read the complete diary back so all past entries are displayed.
        with open(DIARY_FILE, "r", encoding="utf-8") as diary:
            print("\nDiary entries:")
            print(diary.read(), end="")
    except OSError as error:
        # Report file-system errors instead of failing silently.
        print(f"File operation error: {error}")


if __name__ == "__main__":
    main()
