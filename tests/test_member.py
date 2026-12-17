import unittest
from src.models.member import Member


class TestMember(unittest.TestCase):
    def test_create_valid_member(self) -> None:
        member = Member(member_id="M001", name="Budi Santoso", email="budi@example.com")
        self.assertEqual(member.name, "Budi Santoso")

    def test_invalid_email_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            Member(member_id="M002", name="Ani", email="ani-tanpa-at.com")


if __name__ == "__main__":
    unittest.main()
