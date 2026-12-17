import json
from pathlib import Path
from typing import Dict, List, Optional

from src.models.book import Book
from src.models.loan import Loan
from src.models.member import Member


class LibraryService:
    """Service utama untuk mengelola logika bisnis perpustakaan dan persistensi JSON."""

    def __init__(self, data_dir: str = "data") -> None:
        self.data_path = Path(data_dir)
        self.data_path.mkdir(parents=True, exist_ok=True)
        self.db_file = self.data_path / "library_data.json"

        self.books: Dict[str, Book] = {}
        self.members: Dict[str, Member] = {}
        self.loans: Dict[str, Loan] = {}

        self._load_data()

    def _load_data(self) -> None:
        """Memuat data dari file JSON jika tersedia."""
        if not self.db_file.exists():
            return

        with self.db_file.open("r", encoding="utf-8") as file:
            raw = json.load(file)

        self.books = {
            item["book_id"]: Book.from_dict(item) for item in raw.get("books", [])
        }
        self.members = {
            item["member_id"]: Member.from_dict(item) for item in raw.get("members", [])
        }
        self.loans = {
            item["loan_id"]: Loan.from_dict(item) for item in raw.get("loans", [])
        }

    def _save_data(self) -> None:
        """Menyimpan seluruh data ke file JSON."""
        payload = {
            "books": [book.to_dict() for book in self.books.values()],
            "members": [member.to_dict() for member in self.members.values()],
            "loans": [loan.to_dict() for loan in self.loans.values()],
        }
        with self.db_file.open("w", encoding="utf-8") as file:
            json.dump(payload, file, indent=2, ensure_ascii=False)

    # --- Manajemen Buku ---
    def add_book(self, book_id: str, title: str, author: str, stock: int) -> Book:
        if book_id in self.books:
            raise ValueError(f"Buku dengan ID '{book_id}' sudah terdaftar.")
        book = Book(book_id=book_id, title=title, author=author, stock=stock)
        self.books[book_id] = book
        self._save_data()
        return book

    def list_books(self) -> List[Book]:
        return list(self.books.values())

    def search_books(self, keyword: str) -> List[Book]:
        kw = keyword.strip().lower()
        return [
            book
            for book in self.books.values()
            if kw in book.title.lower() or kw in book.author.lower()
        ]

    # --- Manajemen Anggota ---
    def add_member(self, member_id: str, name: str, email: str) -> Member:
        if member_id in self.members:
            raise ValueError(f"Anggota dengan ID '{member_id}' sudah terdaftar.")
        member = Member(member_id=member_id, name=name, email=email)
        self.members[member_id] = member
        self._save_data()
        return member

    def list_members(self) -> List[Member]:
        return list(self.members.values())

    # --- Peminjaman & Pengembalian ---
    def borrow_book(self, book_id: str, member_id: str) -> Loan:
        if book_id not in self.books:
            raise ValueError(f"Buku dengan ID '{book_id}' tidak ditemukan.")
        if member_id not in self.members:
            raise ValueError(f"Anggota dengan ID '{member_id}' tidak ditemukan.")

        book = self.books[book_id]
        book.borrow_one()

        loan_id = f"LN-{len(self.loans) + 1:04d}"
        loan = Loan(loan_id=loan_id, book_id=book_id, member_id=member_id)
        self.loans[loan_id] = loan
        self._save_data()
        return loan

    def return_book(self, loan_id: str) -> Loan:
        if loan_id not in self.loans:
            raise ValueError(f"Transaksi peminjaman '{loan_id}' tidak ditemukan.")

        loan = self.loans[loan_id]
        loan.mark_returned()

        book = self.books.get(loan.book_id)
        if book is not None:
            book.return_one()

        self._save_data()
        return loan

    def list_loans(self, only_active: bool = False) -> List[Loan]:
        loans = list(self.loans.values())
        if only_active:
            return [loan for loan in loans if loan.status == "borrowed"]
        return loans

    def get_book(self, book_id: str) -> Optional[Book]:
        return self.books.get(book_id)

    def get_member(self, member_id: str) -> Optional[Member]:
        return self.members.get(member_id)
