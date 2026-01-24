# Demonstrating B3.1.5 (Encapsulation) and B3.2.4 (Relationships)

class Chapter:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

class Book:
    def __init__(self, title, author):
        # PUBLIC attribute: Anyone can see the title
        self.title = title 
        
        # PROTECTED attribute: Use single underscore _
        # Accessible to this class and subclasses (like ReferenceBook)
        self._author = author 
        
        # PRIVATE attribute: Use double underscore __
        # Information hiding: only this class can see availability
        self.__is_available = True 

        # COMPOSITION: The Book creates its own Chapters.
        # They cannot exist without the Book object.
        self.chapters = [Chapter("Introduction", 5), Chapter("Conclusion", 10)]

    def get_status(self):
        # Public accessor method to view private data
        return self.__is_available

# INHERITANCE: ReferenceBook inherits from Book ("Is-a" relationship)
class ReferenceBook(Book):
    def __init__(self, title, author, shelf_location):
        # Call the parent constructor
        super().__init__(title, author)
        self.shelf_location = shelf_location

    def display_info(self):
        # Can access protected _author but NOT private __is_available
        print(f"Ref Book: {self.title} by {self._author}")

class Member:
    def __init__(self, name):
        self.name = name

class Library:
    def __init__(self, name):
        self.name = name
        # AGGREGATION: The Library 'has' members, but members are 
        # created elsewhere and passed in. They exist if Library is deleted.
        self.members = []

    def add_member(self, member_object):
        self.members.append(member_object)

# --- Instantiation ---
my_library = Library("City Central")
student_1 = Member("Alice") # Member exists independently
my_library.add_member(student_1) # Aggregation in action

my_book = Book("Python Basics", "A. Coder")
print(f"Available: {my_book.get_status()}") # Accessing via method
