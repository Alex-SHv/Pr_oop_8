class  NoteController:
    def __init__(self):
        self.__notes = []

    def add(self, note):
        self.__notes.append(note)

    def delete(self, note):
        if note in self.__notes:
            self.__notes.remove(note)
        else:
            print("Такой заметки нет в списке.")

    def getAll(self):
        return self.__notes

    def find_by_title(self, title):
        found_notes = []
        for note in self.__notes:
            if note.title.lower() == title.lower():
                found_notes.append(note)
        return found_notes