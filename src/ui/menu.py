from src.services.library_service import LibraryService


class LibraryMenu:
    """Console (CLI) interface for interacting with LibraryService."""

    def __init__(self, service: LibraryService) -> None:
        self.service = service

    def run(self) -> None:
        while True:
            self._print_header()
            choice = input("Select menu (0-8): ").strip()

            try:
                if choice == "1":
                    self._handle_add_book()
                elif choice == "2":
                    self._handle_list_books()
                elif choice == "3":
                    self._handle_search_books()
                elif choice == "4":
                    self._handle_add_member()
                elif choice == "5":
                    self._handle_list_members()
                elif choice == "6":
                    self._handle_borrow_book()
                elif choice == "7":
                    self._handle_return_book()
                elif choice == "8":
                    self._handle_list_loans()
                elif choice == "0":
                    print("\nThank you for using the Library Management System!")
                    break
                else:
                    print("\n[!] Invalid choice. Please enter a number from 0 to 8.")
            except ValueError as err:
                print(f"\n[!] Error: {err}")

    def _print_header(self) -> None:
        print("\n" + "=" * 48)
        print("     LIBRARY MANAGEMENT SYSTEM (PYTHON OOP)")
        print("=" * 48)
        print("1. Add New Book")
        print("2. View All Books")
        print("3. Search Books")
        print("4. Register New Member")
        print("5. View All Members")
        print("6. Borrow Book")
        print("7. Return Book")
        print("8. View Loan History")
        print("0. Exit")
        print("-" * 48)

    def _handle_add_book(self) -> None:
        book_id = input("Book ID (e.g. B001): ").strip()
        title = input("Book Title: ").strip()
        author = input("Author: ").strip()
        stock_str = input("Stock Quantity: ").strip()
        if not stock_str.isdigit():
            raise ValueError("Stock must be a positive integer.")
        book = self.service.add_book(book_id, title, author, int(stock_str))
        print(f"\n[OK] Book '{book.title}' added successfully.")

    def _handle_list_books(self) -> None:
        books = self.service.list_books()
        if not books:
            print("\nNo books registered yet.")
            return
        print("\n--- Book List ---")
        for b in books:
            status = "Available" if b.is_available() else "Out of Stock"
            print(f"[{b.book_id}] {b.title} - {b.author} | Stock: {b.stock} ({status})")

    def _handle_search_books(self) -> None:
        keyword = input("Enter title/author keyword: ").strip()
        results = self.service.search_books(keyword)
        if not results:
            print("\nNo matching books found.")
            return
        print("\n--- Search Results ---")
        for b in results:
            print(f"[{b.book_id}] {b.title} - {b.author} | Stock: {b.stock}")

    def _handle_add_member(self) -> None:
        member_id = input("Member ID (e.g. M001): ").strip()
        name = input("Full Name: ").strip()
        email = input("Email: ").strip()
        member = self.service.add_member(member_id, name, email)
        print(f"\n[OK] Member '{member.name}' registered successfully.")

    def _handle_list_members(self) -> None:
        members = self.service.list_members()
        if not members:
            print("\nNo members registered yet.")
            return
        print("\n--- Member List ---")
        for m in members:
            print(f"[{m.member_id}] {m.name} ({m.email})")

    def _handle_borrow_book(self) -> None:
        book_id = input("Book ID to borrow: ").strip()
        member_id = input("Borrower Member ID: ").strip()
        loan = self.service.borrow_book(book_id, member_id)
        print(f"\n[OK] Book borrowed successfully! Transaction ID: {loan.loan_id}")

    def _handle_return_book(self) -> None:
        loan_id = input("Loan Transaction ID (e.g. LN-0001): ").strip()
        loan = self.service.return_book(loan_id)
        print(f"\n[OK] Book for transaction {loan.loan_id} returned successfully.")

    def _handle_list_loans(self) -> None:
        loans = self.service.list_loans()
        if not loans:
            print("\nNo loan history yet.")
            return
        print("\n--- Loan History ---")
        for l in loans:
            print(
                f"[{l.loan_id}] Book: {l.book_id} | Member: {l.member_id} "
                f"| Status: {l.status} | Borrowed: {l.borrowed_at}"
            )
        
