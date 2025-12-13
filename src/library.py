import random

class Book:
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str):
        """
        Initialize book
        
        Args:
            title: Book title
            author: Author name
            year: Publication year
            genre: Book genre
            isbn: ISBN
        """
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn

    def __repr__(self):
        """Return a string representation of the book"""
        return f"('{self.title}', '{self.author}', {self.year}, '{self.genre}', '{self.isbn}')"


class FictionBook(Book):
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str, literary_movement: str):
        """
        Initialize a fiction book
        
        Args:
            title: Book title
            author: Author name
            year: Publication year
            genre: Book genre
            isbn: ISBN
            literary_movement: Literary movement
        """
        super().__init__(title, author, year, genre, isbn)
        self.literary_movement = literary_movement
    
    def __repr__(self):
        """Return a string representation of the fiction book"""
        return f"{super().__repr__()[:-1]}, '{self.literary_movement}')"
    
    def is_classic(self):
        """Check if the book is classic (published before 1940)"""
        return self.year < 1940

class NonFictionBook(Book):
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str, topic: str):
        """
        Initialize a fiction book
        
        Args:
            title: Book title
            author: Author name
            year: Publication year
            genre: Book genre
            isbn: ISBN
            topic: Specific topic
        """
        super().__init__(title, author, year, genre, isbn)
        self.topic = topic
    
    def __repr__(self):
        """Return a string representation of non-fiction book"""
        return f"{super().__repr__()[:-1]}, '{self.topic}')"
    
    def is_recent(self):
        """Check if the book is recent (published in the last 10 years)"""
        current_year = 2024
        return current_year - self.year <= 10

class BookCollection:
    def __init__(self, books: list[Book]):
        """Initialize book collection"""
        self.books = books
    
    def __repr__(self):
        """Return a string representation of the book collection"""
        if len(self.books) == 0:
            return 'Empty book collection'

        return f'{self.books}'

    def __getitem__(self, index):
        """
        Access a book by index or slice
        
        Args:
            index: Integer index or slice
            
        Returns:
            Book: If index is an integer
            Book list
            str: Message if collection is empty
        """
        if len(self.books) == 0:
            return 'Empty book collection'
        
        return self.books[index]

    def __iter__(self):
        """Return an iterator over the books in collection"""
        return iter(self.books)

    def __len__(self):
        """
        Return the number of elements in the books list

        Returns:
            int: The number of elements in the books list
        """
        return len(self.books)

    def add_book(self, book: Book):
        """
        Add book to the collection
        
        Args:
            book: The Book object to add
        """
        self.books.append(Book(title=book.title, author=book.author, genre=book.genre, year=book.year, isbn=book.isbn))
        print(f'added book: {book}')

    def remove_book_by_title(self, title: str):
        """
        Remove book from collection by title
        
        Args:
            title: Title of the book to remove
        """
        removed = False
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                removed = True
                print(f'removed book by title: {book}')
        
        if not removed:
            print('No book with this title')

    def remove_book_by_isbn(self, isbn: str):
        """
        Remove book from collection by ISBN
        
        Args:
            isbn: ISBN of the book to remove
        """
        removed = False
        for book in self.books:
            if book.isbn == isbn:
                self.books.remove(book)
                removed = True
                print(f'removed book by isbn: {book}')
        if not removed:
            print('No book with this isbn')


class IndexDict:
    def __init__(self):
        """Initialize an index dictionary for books by ISBN, author, and year"""
        self.isbn_index = {}
        self.author_index = {}
        self.year_index = {}

    def __iter__(self):
        return iter(self.isbn_index.values())

    def __len__(self):
        return len(self.isbn_index)
    
    def __getitem__(self, key):
        """
        Access by key format
        
        - 'isbn:123' - get book by ISBN
        - 'author:Author' - get books by author
        - 'year:1869' - get books by year
        
        Args:
            key: String in format 'type:value'
            
        Returns:
            Book or set: Single book for ISBN, set of books for author/year
        """
        if not isinstance(key, str):
            return 'Key must be string'
        
        if key.startswith('isbn:'):
            isbn = key[5:]
            book = self.isbn_index.get(isbn)
            if book is None:
                return 'No book with this isbn'
            return book
            
        elif key.startswith('author:'):
            author = key[7:]
            if author not in self.author_index:
                return 'No book with this author'
            return self.author_index[author]
            
        elif key.startswith('year:'):
            year = int(key[5:])
            
            if year not in self.year_index:
                return 'No book with this year'
            return self.year_index[year]
            
        else:
            return 'Unknown key format'

    def add_book(self, book: Book):
        """
        Add book to all indexes
        
        Args:
            book: The Book object to index
        """
        if book.year not in self.year_index:
            self.year_index[book.year] = set()
        if book.author not in self.author_index:
            self.author_index[book.author] = set()
        if book.isbn not in self.isbn_index:
            self.isbn_index[book.isbn] = book

        self.year_index[book.year].add(book)
        self.author_index[book.author].add(book)

    def remove_book(self, book: Book):
        """
        Remove book from all indexes
        
        Args:
            book: The Book object to remove
        """
        if book.year in self.year_index:
            self.year_index[book.year].remove(book)
            self.author_index[book.author].remove(book)
            del self.isbn_index[book.isbn]

    def get_by_isbn(self, isbn: str):
        """
        Return book by ISBN
        
        Args:
            isbn: ISBN to search for
            
        Returns:
            Book: If found
            str: Message if not found
        """
        return self.isbn_index.get(isbn, 'No book with this isbn')

    def get_by_author(self, author: str):
        """
        Return book by author
        
        Args:
            author: Author to search for
            
        Returns:
            Book: If found
            str: Message if not found
        """
        return self.author_index.get(author, 'No book with this author')

    def get_by_year(self, year: int):
        """
        Return book by year
        
        Args:
            year: Year to search for
            
        Returns:
            Book: If found
            str: Message if not found
        """
        return self.year_index.get(year, 'No book with this year')


class Library:
    def __init__(self, book_collection: BookCollection, index_dict: IndexDict):
        """
        Initialize a library with a book collection and index dictionary
        
        Args:
            book_collection: Collection of books
            index_dict: Indexed dictionary
        """
        self.book_collection = book_collection
        self.index_dict = index_dict

        for book in book_collection:
            self.index_dict.add_book(book)

    def get_by_isbn(self, isbn: str):
        """
        Get book by ISBN
        
        Args:
            isbn: ISBN to search for
            
        Returns:
            Book: If found
            str: Message if not found
        """
        return self.index_dict.get_by_isbn(isbn)
        
    def get_by_author(self, author: str):
        """
        Get books by author
        
        Args:
            author: Author name to search for
            
        Returns:
            set: Set of books by author
            str: Message if no books found
        """
        return self.index_dict.get_by_author(author)

    def get_by_year(self, year: int):
        """
        Get books by year
        
        Args:
            year: Publication year to search for
            
        Returns:
            set: Set of books by year
            str: Message if no books found
        """
        return self.index_dict.get_by_year(year)
    
    def get_by_genre(self, genre: str):
        """
        Get books by genre
        
        Args:
            genre: Genre to search for
            
        Returns:
            list: List of books by genre
            None: If no books found (prints message)
        """
        book_by_genre = []
        for book in self.book_collection:
            if book.genre == genre:
                book_by_genre.append(book)

        if book_by_genre:
            return book_by_genre
        else:
            print('No books with this genre')
            return
    
class Simulation:
    def __init__(self, library: Library):
        """
        Initialize simulation with a library
        
        Args:
            library: The Library object to simulate
        """
        self.library = library
    
    def step(self):
        """
        Execute one step of the simulation with a random event
        
        Returns:
            Various: Results of search operations, None for other events
        """

        event = random.choices(['add', 'remove_random', 'search_by_author', 'search_by_genre', 'search_by_year', 'get_nonexistent'])[0]

        if event == 'add':
            print('add')
            book_to_add = Book(title='Bebra', author='yegor', year=2020, genre='fantasy', isbn='123')
            self.library.book_collection.add_book(book_to_add)
            self.library.index_dict.add_book(book_to_add) 
        
        elif event == 'remove_random':
            print('remove_random')
            if self.library.book_collection.books:
                book = random.choice(self.library.book_collection.books)

                self.library.book_collection.remove_book_by_title(book.title)
                self.library.index_dict.remove_book(book)

        elif event == 'search_by_author':
            print('search_by_author')
            author = random.choices(['Михаил Булгаков', 'Фёдор Достоевский', 'Лев Толстой', 'Александр Пушкин'])[0]
            book = self.library.get_by_author(author)
            return book
        elif event == 'search_by_genre':
            print('search_by_genre')
            genre = random.choices(['роман', 'повесть', 'поэма'])[0]
            book = self.library.get_by_genre(genre)
            return book
        elif event == 'search_by_year':
            print('search_by_year')
            year = random.choices([1967, 1925, 1866, 1869, 1833, 1877])[0]
            book = self.library.get_by_year(year)
            return book
        elif event == 'get_nonexistent':
            print('get_nonexistent')
            isbn = str(random.randint(1, 1000))
            book = self.library.get_by_isbn(isbn)
    
    def run_simulation(self, steps: int = 20, seed: int | None = None):
        """
        Run the simulation for a specified number of steps
        
        Args:
            steps: Number of simulation steps to run
            seed: Random seed for reproducible results
        """
        if seed is not None:
            random.seed(seed)
        
        for step in range(steps):
            result = self.step()
            if result is not None:
                print(result) 
    