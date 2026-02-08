def add_note():
    note = input("Write your note: ")
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    print("Note added!")

def view_notes():
    try:
        with open("notes.txt", "r") as f:
            notes = f.readlines()
        if not notes:
            print("No notes yet.")
        else:
            print("\nYour notes:")
            for idx, note in enumerate(notes, start=1):
                print(f"{idx}. {note.strip()}")
    except FileNotFoundError:
        print("No notes yet.")

def delete_all_notes():
    with open("notes.txt", "w") as f:
        pass
    print("All notes deleted!")

def delete_single_note():
    try:
        with open("notes.txt", "r") as f:
            notes = f.readlines()
        if not notes:
            print("No notes to delete.")
            return
        view_notes()
        idx = int(input("Enter the number of the note to delete: "))
        if 1 <= idx <= len(notes):
            removed = notes.pop(idx - 1)
            with open("notes.txt", "w") as f:
                f.writelines(notes)
            print(f"Deleted note: {removed.strip()}")
        else:
            print("Invalid number.")
    except FileNotFoundError:
        print("No notes to delete.")

def search_notes():
    keyword = input("Enter keyword to search: ").lower()
    try:
        with open("notes.txt", "r") as f:
            notes = f.readlines()
        results = [(i+1, note.strip()) for i, note in enumerate(notes) if keyword in note.lower()]
        if results:
            print("\nSearch results:")
            for idx, note in results:
                print(f"{idx}. {note}")
        else:
            print("No notes found with that keyword.")
    except FileNotFoundError:
        print("No notes yet.")

# --- Main menu ---
while True:
    print("\n--- Personal Notes ---")
    print("1. Add a note")
    print("2. View all notes")
    print("3. Delete all notes")
    print("4. Delete a single note")
    print("5. Search notes")
    print("6. Exit")

    choice = input("Choose 1-6: ")

    if choice == "1":
        add_note()
    elif choice == "2":
        view_notes()
    elif choice == "3":
        delete_all_notes()
    elif choice == "4":
        delete_single_note()
    elif choice == "5":
        search_notes()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1-6.")
