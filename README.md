# Library Management & Book Borrowing System (Python OOP)

A Python CLI application built with a professional architecture (*Separation of Concerns*), separating `models/`, `services/`, `ui/`, and `tests/`.

## Project Structure

```text
├── README.md
├── requirements.txt
├── main.py
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── book.py
│   │   ├── member.py
│   │   └── loan.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── library_service.py
│   └── ui/
│       ├── __init__.py
│       └── menu.py
└── tests/
    ├── __init__.py
    ├── test_book.py
    ├── test_member.py
    └── test_library_service.py
```

## How to Run the Application

1. Make sure Python 3.8+ is installed.
2. Open a terminal (Git Bash / CMD / PowerShell) in this project folder.
3. Run the application:
   ```bash
   python main.py
   ```
4. Run unit tests:
   ```bash
   python -m unittest discover -s tests -v
   ```

---

## Git & GitHub Guide via Terminal (Git Bash)

### 1. Create a New Repository on GitHub
1. Log in to [github.com](https://github.com).
2. Click the **+** button in the top right → **New repository**.
3. Enter a repository name (e.g., `Python-Final-Exam`), then click **Create repository**.
4. Copy the repository URL (e.g., `https://github.com/username/Python-Final-Exam.git`).

### 2. Upload the Project to GitHub via Git Bash
1. Right-click inside this project folder → select **Open Git Bash here**.
2. Run the following commands one by one:
   ```bash
   # Initialize git in the project folder
   git init

   # Stage all files
   git add .

   # Commit changes
   git commit -m "Initial commit: Library Management System (Python OOP)"

   # Rename main branch to main
   git branch -M main

   # Connect to your GitHub repository (replace with your repo URL)
   git remote add origin https://github.com/username/Python-Final-Exam.git

   # Push to GitHub
   git push -u origin main
   ```

### 3. How to Clone the Repository on Another Computer
```bash
git clone https://github.com/username/Python-Final-Exam.git
cd Python-Final-Exam
python main.py
```
