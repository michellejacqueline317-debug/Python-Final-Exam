##Library & Book Borrowing Management System (Python OOP)

A Python-based CLI application with a professional architecture (Separation of Concerns): separating models/, services/, ui/, and tests/.

Project Structure

├── README.md
├── requirements.txt
├── main.py
├── src/
│   ├── **init**.py
│   ├── models/
│   │   ├── **init**.py
│   │   ├── book.py
│   │   ├── member.py
│   │   └── loan.py
│   ├── services/
│   │   ├── **init**.py
│   │   └── library_service.py
│   └── ui/
│       ├── **init**.py
│       └── menu.py
└── tests/
├── **init**.py
├── test_book.py
├── test_member.py
└── test_library_service.py

How to Run the Application

1. Make sure Python 3.8+ is installed.
2. Open a terminal (Git Bash / CMD / PowerShell) in this project folder.
3. Run the application:
python main.py
4. Run unit tests:
python -m unittest discover -s tests -v

Guide to Uploading & Opening GitHub via Terminal (Git Bash)

What the teacher means by "open GitHub via terminal using Git Bash" is managing project code from your computer to GitHub using git commands in the Git Bash app (not uploading manually through a browser).

1. Create a New Repository on GitHub
2. Log in to github.com.
3. Click the + button in the top-right corner → New repository.
4. Enter a repository name (e.g., aplikasi-perpustakaan-python), then click Create repository.
5. Copy the repository URL (example: [https://github.com/username/aplikasi-perpustakaan-python.git](https://github.com/username/aplikasi-perpustakaan-python.git)).
6. Upload the Project from Your Laptop to GitHub via Git Bash
7. Right-click inside this project folder → select Open Git Bash here.
8. Run the following commands one by one:
# Initialize git in the project folder


git init
# Add all files to staging


git add .
# Save changes (commit)


git commit -m "Initial commit: Python OOP Library Management System"
# Rename the default branch to main


git branch -M main
# Connect to your GitHub repository (replace the URL with your repo URL)


git remote add origin [https://github.com/username/aplikasi-perpustakaan-python.git](https://github.com/username/aplikasi-perpustakaan-python.git)
# Upload (push) to GitHub


git push -u origin main
9. How to Download (Clone) a GitHub Repository on Another Computer
If your teacher or you want to open the project from GitHub via Git Bash on another computer:
git clone [https://github.com/username/aplikasi-perpustakaan-python.git](https://github.com/username/aplikasi-perpustakaan-python.git)
cd aplikasi-perpustakaan-python
python main.py
