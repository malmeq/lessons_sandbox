


class Book:
    def __init__(self, title, author, pages, location, is_damaged = False, ganre = None):
        self.title = title
        self.author = author
        self.pages = pages
        self.location = location
        self.is_damaged = is_damaged
        self.ganre = ganre

    def repair(self):
        if self.is_damaged == True:
            self.is_damaged = False
        else:
            print("Книга уже в идеальном состоянии")

    def change_location(self, new_location):
        if self.location == new_location:
            print(f"Книга уже находится в {self.location}")
        else:
            self.location = new_location

    def __str__(self):
        return f"{self.title} ({self.author}), {self.pages} стр., Состояние: {"Порвана" if self.is_damaged else "целая"}, Локация: {self.location}"

    def __repr__(self):
        return f"{self.title}"


class AudioBook(Book):
    def __init__(self, title, author, pages, location, is_damaged, ganre, narrator, duration_hours):
        super().__init__(title, author, pages, location, is_damaged, ganre)
        self.narrator = narrator
        self.duration_hours = duration_hours

    def __str__(self):
        return f"{self.title} ({self.author}), {self.pages} стр., Состояние: {"Порвана" if self.is_damaged else "целая"}, Локация: {self.location}, Чтец: {self.narrator}, Время: {self.duration_hours}"


class Library:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.inventory = []

    def add_book(self, book):
        book.change_location(self.address)
        self.inventory.append(book)

    def remove_book(self, book):
        if book not in self.inventory:
            print(f"{book.title} нет в фонде")
        else:
            book.remove(self.inventory)

    def __str__(self):
        return f"Библиотека {self.name} по адресу {self.address}. Книг в фонде {len(self.inventory)}"

class Reader:
    def __init__(self, name, current_books = None):
        self.name = name
        self.current_books = current_books if current_books is not None else []

    def borrow_book(self, book, library):
        if book in library.inventory:
            library.inventory.remove(book)
            book.change_location(f"У читателя {self.name}")
            self.current_books.append(book)
        else:
            print(f"Книга {book.title} выдана другому читателю")

    def return_book(self, book, library):
        self.current_books.remove(book)
        library.inventory.append(book)

class BookClub:
    def __init__(self, name, members, current_read):
        self.name = name
        self.members = members
        self.current_read = current_read

    def add_member(self, member_name):
        self.members.append(member_name)

    def start_reading(self, book):
        self.current_read = book.title
        print(f"Клуб {self.name} начинает читать {book.title}")

    def show_progress(self):
        print(f"{self.members}, {self.current_read.location}")


Book1 = Book("Revizor", "Gogol", '300', 'Athens', True, "Comedy")
AudioBook1 = AudioBook("Revizor", "Gogol", '300', 'Athens', False, "Comedy", "Bob", 301 )
City_library = Library("Main_library", "Moskow")
Vladimir = Reader("Vladimir")

print(Book1)

Book1.repair()


print(Book1)

City_library.add_book(Book1)

print(Book1)

Vladimir.borrow_book(Book1, City_library)

print(Book1)


