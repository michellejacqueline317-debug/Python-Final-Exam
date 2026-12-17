# Product Requirements Document (PRD)
## Library Management & Book Borrowing System (Python OOP + Git/GitHub)

---

## 1. Background & Objectives
This project is a Python CLI application built with a professional project structure (*Recommended Project Architecture*) and managed through **GitHub using Git Bash**. Rather than a single-file script, the application demonstrates:
1. **Object-Oriented Programming (OOP)** with clear *Separation of Concerns*.
2. **Professional Project Structure**: separating `models/`, `services/`, `ui/`, `tests/`, `main.py`, `README.md`, and `requirements.txt`.
3. **Unit Testing** to ensure business logic works reliably.
4. **Version Control (Git & GitHub)** operated via **Git Bash**.

---

## 2. Application Concept
**Application Name:** Library Management & Book Borrowing System (*Library Management System CLI*)  
**Platform:** Console / Terminal (CLI) using Python 3.x  
**Key Highlights:**
- Clear domain entities (`Book`, `Member`, `Loan`), making `models/` and `services/` practical and well-structured.
- Persistent local storage using JSON files in `data/` so data is preserved across sessions.

---

## 3. Project Architecture

```text
library_app/
├── README.md                   # Project overview, setup, and Git Bash guide
├── requirements.txt            # Python dependencies (e.g., pytest)
├── main.py                     # Main entry point to run the application
├── data/                       # JSON data storage (auto-created at runtime)
├── src/                        # Main source code
│   ├── __init__.py
│   ├── models/                 # Domain classes (data representations)
│   │   ├── __init__.py
│   │   ├── book.py             # Book class (id, title, author, stock)
│   │   ├── member.py           # Member class (id, name, email)
│   │   └── loan.py             # Loan class (id, book_id, member_id, status, date)
│   ├── services/               # Business logic & data coordination
│   │   ├── __init__.py
│   │   └── library_service.py  # Add/search/borrow/return logic & JSON persistence
│   └── ui/                     # User interface (console menu & I/O)
│       ├── __init__.py
│       └── menu.py             # Interactive CLI menu
└── tests/                      # Comprehensive unit tests
    ├── __init__.py
    ├── test_book.py            # Unit tests for Book model
    ├── test_member.py          # Unit tests for Member model
    └── test_library_service.py # Unit tests for borrow & return logic
```

**Core Principle:** *Separation of Concerns* — Business logic (`services/`) and data models (`models/`) are completely separated from the terminal interface (`ui/`).

---

## 4. Functional Requirements

| ID | Feature | Description |
|---|---|---|
| **FR-01** | Book Management | Add new books, view all books, search books by title/author, and check stock availability. |
| **FR-02** | Member Management | Register new library members and view all registered members. |
| **FR-03** | Book Borrowing | Members borrow books; the system validates stock (`stock > 0`), decreases stock, and records the loan transaction. |
| **FR-04** | Book Returning | Members return books; the system updates loan status to `returned` and increases book stock. |
| **FR-05** | Loan History | Display active and returned loan transactions. |
| **FR-06** | Data Persistence | Books, members, and loans are automatically saved and loaded from JSON files in `data/`. |

---

## 5. Non-Functional Requirements
1. **Clean Code & OOP:** Uses classes, methods, type hints, and clear docstrings.
2. **Error Handling:** Invalid menu or numeric inputs must not crash the application.
3. **Automated Testing:** Core features have unit tests in `tests/` and pass 100% with `pytest` or `python -m unittest`.
4. **GitHub Ready:** Includes `.gitignore` (ignoring `__pycache__/`, `.venv/`, temporary files) and `README.md`.
