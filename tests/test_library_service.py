import tempfile
import unittest
from src.services.library_service import LibraryService


class TestLibraryService(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.service = LibraryService(data_dir=self.temp_dir.name)
        self.service.add_book("B001", "Clean Code", "Robert C. Martin", 2)
        self.service.add_member("M001", "Siti Aminah", "siti@example.com")

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_borrow_and_return_flow(self) -> None:
        loan = self.service.borrow_book("B001", "M001")
        self.assertEqual(loan.status, "borrowed")
        self.assertEqual(self.service.get_book("B001").stock, 1)

        returned = self.service.return_book(loan.loan_id)
        self.assertEqual(returned.status, "returned")
        self.assertEqual(self.service.get_book("B001").stock, 2)

    def test_search_books(self) -> None:
        results = self.service.search_books("clean")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].book_id, "B001")

    def test_persistence_across_instances(self) -> None:
        self.service.borrow_book("B001", "M001")
        new_service = LibraryService(data_dir=self.temp_dir.name)
        self.assertEqual(len(new_service.list_books()), 1)
        self.assertEqual(new_service.get_book("B001").stock, 1)
        self.assertEqual(len(new_service.list_loans(only_active=True)), 1)


if __name__ == "__main__":
    unittest.main()
