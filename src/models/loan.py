from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Loan:
    """Representasi entitas Transaksi Peminjaman Buku."""

    loan_id: str
    book_id: str
    member_id: str
    borrowed_at: str = field(
        default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    returned_at: Optional[str] = None
    status: str = "borrowed"

    def mark_returned(self) -> None:
        """Menandai peminjaman sudah dikembalikan."""
        if self.status == "returned":
            raise ValueError(f"Peminjaman {self.loan_id} sudah dikembalikan sebelumnya.")
        self.status = "returned"
        self.returned_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self) -> dict:
        return {
            "loan_id": self.loan_id,
            "book_id": self.book_id,
            "member_id": self.member_id,
            "borrowed_at": self.borrowed_at,
            "returned_at": self.returned_at,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Loan":
        return cls(
            loan_id=data["loan_id"],
            book_id=data["book_id"],
            member_id=data["member_id"],
            borrowed_at=data["borrowed_at"],
            returned_at=data.get("returned_at"),
            status=data.get("status", "borrowed"),
        )
