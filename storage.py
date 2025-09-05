import csv
from pathlib import Path
from typing import List
from models import Book, Member, Loan

BOOKS_FILE = "books.csv"
MEMBERS_FILE = "members.csv"
LOANS_FILE = "loans.csv"
CSV_HEADERS = {
    BOOKS_FILE: ["ISBN", "Title", "Author", "CopiesAvailable"],
    MEMBERS_FILE: ["MemberID", "Name", "PasswordHash", "Role"],
    LOANS_FILE: ["LoanID", "MemberID", "ISBN", "IssueDate", "DueDate", "ReturnDate"]
}

class CSVStorage:
    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        data_dir.mkdir(parents=True, exist_ok=True)
        for fname in CSV_HEADERS:
            target = self.data_dir / fname
            if not target.exists():
                with target.open("w", newline='', encoding='utf-8') as f:
                    import csv
                    writer = csv.writer(f)
                    writer.writerow(CSV_HEADERS[fname])

    def read_books(self) -> List[Book]:
        rows = []
        with (self.data_dir / BOOKS_FILE).open(newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for r in reader:
                rows.append(Book(r["ISBN"], r["Title"], r["Author"], int(r["CopiesAvailable"])))
        return rows

    def write_books(self, books: List[Book]):
        with (self.data_dir / BOOKS_FILE).open("w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADERS[BOOKS_FILE])
            for b in books:
                writer.writerow([b.isbn, b.title, b.author, b.copies_available])

    def read_members(self) -> List[Member]:
        rows = []
        with (self.data_dir / MEMBERS_FILE).open(newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for r in reader:
                rows.append(Member(r["MemberID"], r["Name"], r["PasswordHash"], r["Role"]))
        return rows

    def write_members(self, members: List[Member]):
        with (self.data_dir / MEMBERS_FILE).open("w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADERS[MEMBERS_FILE])
            for m in members:
                writer.writerow([m.member_id, m.name, m.password_hash, m.role])

    def read_loans(self) -> List[Loan]:
        rows = []
        with (self.data_dir / LOANS_FILE).open(newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for r in reader:
                rows.append(Loan(r["LoanID"], r["MemberID"], r["ISBN"], r["IssueDate"], r["DueDate"], r.get("ReturnDate","")))
        return rows

    def write_loans(self, loans: List[Loan]):
        with (self.data_dir / LOANS_FILE).open("w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADERS[LOANS_FILE])
            for L in loans:
                writer.writerow([L.loan_id, L.member_id, L.isbn, L.issue_date, L.due_date, L.return_date or ""])
