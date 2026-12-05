"""Simple Note Manager

This beginner-friendly program demonstrates basic file handling.
It lets the user save a note to a text file and then displays all saved notes.
"""

FILE_NAME = "my_notes.txt"


def save_note(note):
    """Append one note to the file without removing older notes."""
    try:
        # The "a" mode adds text to the end of the file.
        with open(FILE_NAME, "a", encoding="utf-8") as file:
            file.write(note + "\n")
        print("Note saved successfully.")
    except OSError as error:
        # File errors can happen because of permissions or disk problems.
        print(f"Could not save the note: {error}")


def show_notes():
    """Read and display every note stored in the file."""
    try:
        # The "r" mode opens an existing file for reading.
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            notes = file.readlines()

        if not notes:
            print("No notes have been saved yet.")
            return

        print("\nYour saved notes:")
        for number, note in enumerate(notes, start=1):
            print(f"{number}. {note.strip()}")

    except FileNotFoundError:
        # This happens when the user tries to read before saving any note.
        print("No notes file found. Save your first note!")


def main():
    print("=== Simple Note Manager ===")
    note = input("Enter a note: ").strip()

    if note:
        save_note(note)
    else:
        print("An empty note was not saved.")

    show_notes()


if __name__ == "__main__":
    main()


# Sample run:
# Enter a note: Practice Python file handling
# Note saved successfully.
#
# Your saved notes:
# 1. Practice Python file handling
