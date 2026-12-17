import unittest
from src.models.book import Book


class TestBook(unittest.TestCase):
    def test_create_valid_book(self) -> None:
        book = Book(book_id="B001", title="Laskar Pelangi", author="Andrea Hirata", stock=3)
        self.assertEqual(book.title, "Laskar Pelangi")
        self.assertTrue(book.is_available())

    def test_borrow_and_return_book(self) -> None:
        book = Book(book_id="B001", title="Laskar Pelangi", author="Andrea Hirata", stock=1)
        book.borrow_one()
        self.assertEqual(book.stock, 0)
        self.assertFalse(book.is_available())

        with self.assertRaises(ValueError):
            book.borrow_one()

        book.return_one()
        self.assertEqual(book.stock, 1)
        self.assertTrue(book.is_available())

    def test_negative_stock_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            Book(book_id="B002", title="Test", author="Author", stock=-1)


if __name__ == "__main__":
    unittest.main()
