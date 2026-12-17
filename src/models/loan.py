from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Loan:
    """Representation of a Book Loan transaction entity."""

    loan_id: str
    book_id: str
    member_id: str
    borrowed_at: str = field(
        default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    returned_at: Optional[str] = None
    status: str = "borrowed"

    def mark_returned(self) -> None:
        """Mark the loan as returned."""
        if self.status == "returned":
            raise ValueError(f"Loan {self.loan_id} has already been returned.")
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
