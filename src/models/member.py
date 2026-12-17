from dataclasses import dataclass


@dataclass
class Member:
    """Representation of a Library Member entity."""

    member_id: str
    name: str
    email: str

    def __post_init__(self) -> None:
        if not self.member_id.strip():
            raise ValueError("Member ID cannot be empty.")
        if not self.name.strip():
            raise ValueError("Member name cannot be empty.")
        if "@" not in self.email or not self.email.strip():
            raise ValueError("Invalid member email format.")

    def to_dict(self) -> dict:
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Member":
        return cls(
            member_id=data["member_id"],
            name=data["name"],
            email=data["email"],
        )
