from dataclasses import dataclass


@dataclass
class Member:
    """Representasi entitas Anggota perpustakaan."""

    member_id: str
    name: str
    email: str

    def __post_init__(self) -> None:
        if not self.member_id.strip():
            raise ValueError("ID anggota tidak boleh kosong.")
        if not self.name.strip():
            raise ValueError("Nama anggota tidak boleh kosong.")
        if "@" not in self.email or not self.email.strip():
            raise ValueError("Format email anggota tidak valid.")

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
