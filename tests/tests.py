import unittest
import random
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from src.book import *


class TestBook(unittest.TestCase):
    """Tests for Book class."""
    
    def test_book_creation(self):
        """Test that Book object is created with correct attributes."""

        book = Book("Обломов", "Гончаров", 1856, "роман", "123-456")
        
        self.assertEqual(book.title, "Обломов")
        self.assertEqual(book.author, "Гончаров")
        self.assertEqual(book.year, 1856)
        self.assertEqual(book.genre, "роман")
        self.assertEqual(book.isbn, "123-456")
    
    def test_book_repr(self):
        """Test string representation of a Book."""

        book = Book('Обломов', 'Гончаров', 1856, 'роман', '123-456')
        expected = """('Обломов', 'Гончаров', 1856, 'роман', '123-456')"""
        self.assertEqual(repr(book), expected)

class TestFictionBook(unittest.TestCase):
    """Tests for FictionBook class."""
    
    def test_fiction_book_creation(self):
        """Test that FictionBook object is created with correct attributes."""

        book = FictionBook("Обломов", "Гончаров", 1856, "роман", "123-456", 'романтизм')
        
        self.assertEqual(book.title, "Обломов")
        self.assertEqual(book.author, "Гончаров")
        self.assertEqual(book.year, 1856)
        self.assertEqual(book.genre, "роман")
        self.assertEqual(book.isbn, "123-456")
        self.assertEqual(book.literary_movement, "романтизм")
    
    def test_book_repr(self):
        """Test string representation of FictionBook."""

        book = FictionBook('Обломов', 'Гончаров', 1856, 'роман', '123-456', 'романтизм')
        expected = """('Обломов', 'Гончаров', 1856, 'роман', '123-456', 'романтизм')"""
        self.assertEqual(repr(book), expected)

    def test_is_classic(self):
        """Test is_classic method."""

        book = FictionBook('Обломов', 'Гончаров', 1856, 'роман', '123-456', 'романтизм')
        self.assertEqual(book.is_classic(), True)

        book = FictionBook('Обломов', 'Новая жизнь', 2015, 'роман', '123-457', 'романтизм')
        self.assertEqual(book.is_classic(), False)


class TestNonFictionBook(unittest.TestCase):
    """Tests for NonFictionBook class."""
    
    def test_nonfiction_book_creation(self):
        """Test that NonFictionBook object is created with correct attributes."""

        book = NonFictionBook("Обломов", "Второй закон Ньютона", 1856, "научная литература", "123-458", 'физика')
        
        self.assertEqual(book.title, "Обломов")
        self.assertEqual(book.author, "Второй закон Ньютона")
        self.assertEqual(book.year, 1856)
        self.assertEqual(book.genre, "научная литература")
        self.assertEqual(book.isbn, "123-458")
        self.assertEqual(book.topic, "физика")
    
    def test_book_repr(self):
        """Test string representation of NonFictionBook."""

        book = NonFictionBook("Обломов", "Второй закон Ньютона", 1856, "научная литература", "123-458", 'физика')
        expected = """('Обломов', 'Второй закон Ньютона', 1856, 'научная литература', '123-458', 'физика')"""
        self.assertEqual(repr(book), expected)

    def test_is_recent(self):
        """Test is_recent method."""

        book = NonFictionBook("Обломов", "Второй закон Ньютона", 1856, "научная литература", "123-458", 'физика')
        self.assertEqual(book.is_recent(), False)

        book = NonFictionBook('Обломов', 'Девятый закон Ньютона', 2015, 'научная литература', '123-459', 'физика')
        self.assertEqual(book.is_recent(), True)


class TestBookCollection(unittest.TestCase):
    """Unit tests for the BookCollection class."""
    
    def setUp(self):
        """Set up test data."""

        self.book1 = Book("Book 1", "Author 1", 2000, "Fiction", "111")
        self.book2 = Book("Book 2", "Author 2", 2001, "Non-Fiction", "222")
        self.book3 = Book("Book 3", "Author 3", 2002, "Fiction", "333")
        self.books = [self.book1, self.book2, self.book3]
        self.collection = BookCollection(self.books)
    
    def test_len(self):
        """Test __len__ method."""

        self.assertEqual(len(self.collection), 3)
    
    def test_getitem_by_index(self):
        """Test accessing books by integer index."""

        self.assertEqual(self.collection[0], self.book1)
        self.assertEqual(self.collection[1], self.book2)
        self.assertEqual(self.collection[2], self.book3)
    
    def test_getitem_by_slice(self):
        """Test accessing books by slice (if implemented)."""

        sliced = self.collection[1:3]
        self.assertEqual(len(sliced), 2)
    
    def test_add_book(self):
        """Test adding book to the collection."""
        book = Book("Обломов", "Гончаров", 1856, "роман", "123-456")
        initial_length = len(self.collection)
        
        self.collection.add_book(book)
        
        self.assertEqual(len(self.collection), initial_length + 1)
        self.assertEqual(self.collection[-1].title, "Обломов")
    
    def test_remove_book_by_title(self):
        """Test removing book by title."""
        initial_length = len(self.collection)
        self.collection.remove_book_by_title("Book 2")
        self.assertEqual(len(self.collection), initial_length - 1)
        
        self.assertEqual(self.collection.remove_book_by_title("Non-existent"), None)
    
    def test_remove_book_by_isbn(self):
        """Test removing book by ISBN."""
        initial_length = len(self.collection)
        self.collection.remove_book_by_isbn("222")
        self.assertEqual(len(self.collection), initial_length - 1)
        
        self.assertEqual(self.collection.remove_book_by_isbn("999"), None)
    
    def test_book_collection_slices(self):
        """Test slices in BookCollection."""
        books = [
            Book("Book 1", "Author 1", 2000, "Genre 1", "001"),
            Book("Book 2", "Author 2", 2001, "Genre 2", "002"),
            Book("Book 3", "Author 3", 2002, "Genre 3", "003"),
        ]
        
        collection = BookCollection(books)
        sliced = collection[1:3]

        self.assertEqual(len(sliced), 2)

    
    def test_empty_collection(self):
        """Test repr on empty collection."""
        empty = BookCollection([])
        self.assertEqual(repr(empty), "Empty book collection")


class TestIndexDict(unittest.TestCase):
    """Unit tests for IndexDict class."""
    
    def setUp(self):
        """Set up test data."""
        self.index = IndexDict()
        self.book1 = Book("Book 1", "Author 1", 2000, "Fiction", "111")
        self.book2 = Book("Book 2", "Author 1", 2000, "Non-Fiction", "222")
        self.book3 = Book("Book 3", "Author 3", 2002, "Fiction", "333")
    
    def test_add_book(self):
        """Test adding book to indexes."""
        self.index.add_book(self.book1)
        
        self.assertEqual(self.index.isbn_index["111"], self.book1)
        self.assertEqual(len(self.index.author_index["Author 1"]), 1)
        self.assertEqual(len(self.index.year_index[2000]), 1)
    
    def test_remove_book(self):
        """Test removing book from indexes."""
        self.index.add_book(self.book1)
        self.index.remove_book(self.book1)
        
        self.assertNotIn("111", self.index.isbn_index)
        self.assertEqual(len(self.index.author_index["Author 1"]), 0)
        self.assertEqual(len(self.index.year_index[2000]), 0)

    def test_getitem_by_isbn(self):
        """Test __getitem__ method with ISBN."""
        
        self.index.add_book(self.book1)
        self.assertEqual(self.index["isbn:111"], self.book1)
    
    def test_getitem_by_author(self):
        """Test __getitem__ method with author."""

        self.index.add_book(self.book1)
        self.index.add_book(self.book2)

        result = self.index["author:Author 1"]

        self.assertEqual(len(result), 2)
        self.assertIn(self.book1, result)
        self.assertIn(self.book2, result)
    
    def test_getitem_by_year(self):
        """Test __getitem__ method with year."""

        self.index.add_book(self.book1)
        self.index.add_book(self.book2)

        result = self.index["year:2000"]

        self.assertEqual(len(result), 2)
        self.assertIn(self.book1, result)
        self.assertIn(self.book2, result)
    
    def test_get_by_isbn(self):
        """Test getting book by ISBN."""
        self.index.add_book(self.book1)
        
        self.assertEqual(self.index.get_by_isbn("111"), self.book1)
        self.assertEqual(self.index.get_by_isbn("999"), "No book with this isbn")
    
    def test_get_by_author(self):
        """Test getting books by author."""
        self.index.add_book(self.book1)
        self.index.add_book(self.book2)
        
        result = self.index.get_by_author("Author 1")
        self.assertIsInstance(result, set)
        self.assertEqual(len(result), 2)
        self.assertEqual(self.index.get_by_author("Unknown"), "No book with this author")
    
    def test_get_by_year(self):
        """Test getting books by year."""
        self.index.add_book(self.book1)
        self.index.add_book(self.book2)
        
        result = self.index.get_by_year(2000)
        self.assertIsInstance(result, set)
        self.assertEqual(len(result), 2)
        self.assertEqual(self.index.get_by_year(1999), "No book with this year")


class TestLibrary(unittest.TestCase):
    """Tests for the Library class."""
    
    def setUp(self):
        """Set up test data."""
        self.book1 = Book("Book 1", "Author 1", 2000, "Fiction", "111")
        self.book2 = Book("Book 2", "Author 1", 2000, "Non-Fiction", "222")
        self.book3 = Book("Book 3", "Author 3", 2002, "Fiction", "333")
        
        self.collection = BookCollection([self.book1, self.book2, self.book3])
        self.index = IndexDict()
        self.library = Library(self.collection, self.index)
    
    def test_get_by_isbn(self):
        """Test get_by_isbn method."""

        self.assertEqual(self.library.get_by_isbn("111"), self.book1)
        self.assertEqual(self.library.get_by_isbn("999"), "No book with this isbn")
    
    def test_get_by_author(self):
        """Test get_by_author method."""

        result = self.library.get_by_author("Author 1")
        self.assertIsInstance(result, set)
        self.assertEqual(len(result), 2)
    
    def test_get_by_year(self):
        """Test get_by_year method."""

        result = self.library.get_by_year(2000)
        self.assertIsInstance(result, set)
        self.assertEqual(len(result), 2)
    
    def test_get_by_genre(self):
        """Test get_by_genre method."""

        result = self.library.get_by_genre("Fiction")
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 2)
        self.assertIsNone(self.library.get_by_genre("Poetry"))


class TestSimulation(unittest.TestCase):
    """Tests for Simulation class."""
    
    def setUp(self):
        """Set up test data."""
        self.book1 = Book("Book 1", "Author 1", 2000, "Fiction", "111")
        self.book2 = Book("Book 2", "Author 2", 2001, "Non-Fiction", "222")
        self.collection = BookCollection([self.book1, self.book2])
        self.index = IndexDict()
        self.library = Library(self.collection, self.index)
        self.simulation = Simulation(self.library)
    
    def test_step_method(self):
        """Test that step method returns appropriate results."""

        results = []
        for i in range(10):
            result = self.simulation.step()
            if result is not None:
                results.append(result)
        
        self.assertTrue(len(results) > 0)
    
    def test_run_simulation_with_seed(self):
        """Test that simulation with seed produces reproducible results."""

        random.seed(123)
        result1 = self.simulation.step()

        random.seed(123)
        result2 = self.simulation.step()

        self.assertEqual(result1, result2)

if __name__ == "__main__":
    unittest.main()