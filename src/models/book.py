from dataclasses import dataclass


@dataclass
class Book:
    """Representation of a Book entity in the library."""

    book_id: str
    title: str
    author: str
    stock: int

    def __post_init__(self) -> None:
        if not self.book_id.strip():
            raise ValueError("Book ID cannot be empty.")
        if not self.title.strip():
            raise ValueError("Book title cannot be empty.")
        if not self.author.strip():
            raise ValueError("Author name cannot be empty.")
        if self.stock < 0:
            raise ValueError("Book stock cannot be negative.")

    def is_available(self) -> bool:
        """Return True if book stock is available for borrowing."""
        return self.stock > 0

    def borrow_one(self) -> None:
        """Decrease book stock by 1 when borrowed."""
        if not self.is_available():
            raise ValueError(f"Book '{self.title}' is out of stock.")
        self.stock -= 1

    def return_one(self) -> None:
        """Increase book stock by 1 when returned."""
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
