from dataclasses import dataclass


@dataclass
class Book:
    """Representasi entitas Buku di perpustakaan."""

    book_id: str
    title: str
    author: str
    stock: int

    def __post_init__(self) -> None:
        if not self.book_id.strip():
            raise ValueError("ID buku tidak boleh kosong.")
        if not self.title.strip():
            raise ValueError("Judul buku tidak boleh kosong.")
        if not self.author.strip():
            raise ValueError("Nama penulis tidak boleh kosong.")
        if self.stock < 0:
            raise ValueError("Stok buku tidak boleh negatif.")

    def is_available(self) -> bool:
        """Mengembalikan True jika stok buku tersedia untuk dipinjam."""
        return self.stock > 0

    def borrow_one(self) -> None:
        """Mengurangi stok buku sebanyak 1 saat dipinjam."""
        if not self.is_available():
            raise ValueError(f"Stok buku '{self.title}' sedang habis.")
        self.stock -= 1

    def return_one(self) -> None:
        """Menambah stok buku sebanyak 1 saat dikembalikan."""
        self.stock += 1

    def to_dict(self) -> dict:
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "stock": self.stock,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Book":
        return cls(
            book_id=data["book_id"],
            title=data["title"],
            author=data["author"],
            stock=int(data["stock"]),
        )
