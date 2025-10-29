from Controller.NoteController import NoteController
from Model.Note import Note

class ConsoleView:
    def __init__(self):
        self.__noteController = NoteController()

    def showAll(self):
        for elem in self.__noteController.getAll():
            print(f"{elem.title}\n{elem.text}\n")

    def add(self):
        print("Enter title:")
        title = input()
        print("Enter text:")
        text = input()

        newNote = Note(title, text)

        self.__noteController.add(newNote)

    def find(self):
        print("Enter a title to search for:")
        title = input()

        found = self.__noteController.find_by_title(title)

        if found:
            print("\nNotes found:\n")
            for note in found:
                print(f"{note.title}\n{note.text}\n")
        else:
            print("No notes with this title were found.")