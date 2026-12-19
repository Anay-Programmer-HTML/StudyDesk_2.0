from .services import create_note, list_notes, delete_note, edit_note_by_id, get_note_by_id
def notes_menu():
    while True:
        print(f""" -----NOTES-----
        1. Add notes
        2. View all notes
        3. Search note by ID
        4. Delete note by ID
        5. Edit note content by ID
        6. Main menu""")
        try:
            choice = int(input("Enter your choice: "))
            if 0 < choice < 7:
                if choice == 1:
                    add_note_cli()
                elif choice == 2:
                    view_notes_cli()
                elif choice == 3:
                    search_note_cli()
                elif choice == 4:
                    delete_note_cli()
                elif choice == 5:
                    edit_note_cli()
                elif choice == 6:
                    print("Returning to main menu")
                    break
            else:
                print("Enter an integer from 1 to 6")
        except ValueError:
            print("Enter an integer")
def add_note_cli():
    subject = input("Enter the subject you want to make notes of: ")
    title = input("Enter the title of note: ")
    lines = []
    while True:
        line = input("Enter your note. Press Enter key for next line, type end to stop: ")
        if line.strip().casefold() == "end":
            break
        lines.append(line)
    content = "\n".join(lines)
    result = create_note(subject, title, content)
    if result:
        print("Note created successfully")
    else:
        print("Unsuccessful in creating note")
def view_notes_cli():
    notes = list_notes()
    if not notes:
        print("No notes exist")
    else:
        for index, note in enumerate(notes, start=1):
            print(f"{note['id']}. {note['subject']} | {note['title']} | {note['date']}")
def search_note_cli():
    try: 
        note_id = int(input("Enter the ID of note you want to view: "))
        note = get_note_by_id(note_id)
        if note:
            print(f"ID: {note['id']}")
            print(f"Subject: {note['subject']}")
            print(f"Title: {note['title']}")
            print(f"Content: {note['content']}")
            print(f"Date: {note['date']}")
        else:
            print(f"No note has {note_id} id")
    except ValueError:
        print("Enter a valid ID")
def delete_note_cli():
    try: 
        note_id = int(input("Enter the ID of note you want to delete: "))
        result = delete_note(note_id)
        if result:
            print(f"Note {note_id} deleted successfully")
        else:
            print(f"No note has {note_id} id")
    except ValueError:
        print("Enter a valid ID")
def edit_note_cli():
    try: 
        note_id = int(input("Enter the ID of note you want to edit: "))
    except ValueError:
        print("Enter a valid ID")
        return
    lines = []
    while True:
        line = input("Type new content. Press enter key to go to next line. Type END to stop")
        if line.strip().casefold() == "end":
            break
        lines.append(line)
    new_content = "\n".join(lines)
    if not new_content.strip():
        print("Content can't be empty")
        return
    result = edit_note_by_id(note_id, new_content)
    if result:
        print("Note edited successfully")
    else:
        print("Unsuccessul in editing note")




