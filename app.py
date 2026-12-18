import streamlit as st                                  # Mengimpor library Streamlit untuk UI web
from src.services.library_service import LibraryService  # Mengimpor logika bisnis perpustakaan

# Mengatur konfigurasi halaman web Streamlit
st.set_page_config(page_title="Library Management System", page_icon="📚", layout="wide")

# Inisialisasi LibraryService di session_state agar data tetap sinkron
if "service" not in st.session_state:
    st.session_state.service = LibraryService(data_dir="data")

service: LibraryService = st.session_state.service

st.title("📚 Library Management System (Python OOP)")

# Menu navigasi di sidebar sebelah kiri
menu = st.sidebar.radio(
    "Navigation",
    [
        "Books",
        "Members",
        "Borrow & Return",
        "Loan History",
    ],
)

if menu == "Books":
    st.header("📖 Book Management")

    # Form untuk menambah buku baru
    with st.expander("➕ Add New Book", expanded=False):
        with st.form("add_book_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            book_id = col1.text_input("Book ID (e.g. B001)")
            title = col2.text_input("Book Title")
            author = col1.text_input("Author")
            stock = col2.number_input("Stock Quantity", min_value=0, step=1, value=1)
            submitted = st.form_submit_button("Add Book")

            if submitted:
                try:
                    book = service.add_book(book_id.strip(), title.strip(), author.strip(), int(stock))
                    st.success(f"Book '{book.title}' added successfully!")
                except ValueError as err:
                    st.error(str(err))

    # Fitur pencarian buku
    keyword = st.text_input("🔍 Search books by title or author", "")
    books = service.search_books(keyword) if keyword.strip() else service.list_books()

    if not books:
        st.info("No books found.")
    else:
        data = [
            {
                "Book ID": b.book_id,
                "Title": b.title,
                "Author": b.author,
                "Stock": b.stock,
                "Status": "Available" if b.is_available() else "Out of Stock",
            }
            for b in books
        ]
        st.dataframe(data, use_container_width=True)

elif menu == "Members":
    st.header("👥 Member Management")

    # Form untuk mendaftarkan anggota baru
    with st.expander("➕ Register New Member", expanded=False):
        with st.form("add_member_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            member_id = col1.text_input("Member ID (e.g. M001)")
            name = col2.text_input("Full Name")
            email = st.text_input("Email")
            submitted = st.form_submit_button("Register Member")

            if submitted:
                try:
                    member = service.add_member(member_id.strip(), name.strip(), email.strip())
                    st.success(f"Member '{member.name}' registered successfully!")
                except ValueError as err:
                    st.error(str(err))

    members = service.list_members()
    if not members:
        st.info("No members registered yet.")
    else:
        data = [
            {"Member ID": m.member_id, "Name": m.name, "Email": m.email}
            for m in members
        ]
        st.dataframe(data, use_container_width=True)

elif menu == "Borrow & Return":
    st.header("🔄 Borrow & Return Books")
    col1, col2 = st.columns(2)

    # Kolom kiri: Peminjaman buku
    with col1:
        st.subheader("📤 Borrow Book")
        with st.form("borrow_form", clear_on_submit=True):
            book_id = st.text_input("Book ID to borrow")
            member_id = st.text_input("Borrower Member ID")
            if st.form_submit_button("Borrow Book"):
                try:
                    loan = service.borrow_book(book_id.strip(), member_id.strip())
                    st.success(f"Book borrowed! Transaction ID: {loan.loan_id}")
                except ValueError as err:
                    st.error(str(err))

    # Kolom kanan: Pengembalian buku
    with col2:
        st.subheader("📥 Return Book")
        with st.form("return_form", clear_on_submit=True):
            loan_id = st.text_input("Loan Transaction ID (e.g. LN-0001)")
            if st.form_submit_button("Return Book"):
                try:
                    loan = service.return_book(loan_id.strip())
                    st.success(f"Book for transaction {loan.loan_id} returned!")
                except ValueError as err:
                    st.error(str(err))

elif menu == "Loan History":
    st.header("📜 Loan History")
    only_active = st.checkbox("Show active loans only", value=False)
    loans = service.list_loans(only_active=only_active)

    if not loans:
        st.info("No loan history yet.")
    else:
        data = [
            {
                "Loan ID": l.loan_id,
                "Book ID": l.book_id,
                "Member ID": l.member_id,
                "Status": l.status,
                "Borrowed At": l.borrowed_at,
                "Returned At": l.returned_at or "-",
            }
            for l in loans
        ]
        st.dataframe(data, use_container_width=True)
