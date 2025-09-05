from dataclasses import dataclass
from typing import Optional

@dataclass
class Book:
    isbn: str
    title: str
    author: str
    copies_available: int

@dataclass
class Member:
    member_id: str
    name: str
    password_hash: str
    role: str  # 'librarian' or 'member'

@dataclass
class Loan:
    loan_id: str
    member_id: str
    isbn: str
    issue_date: str   # YYYY-MM-DD
    due_date: str     # YYYY-MM-DD
    return_date: Optional[str] = ""  # empty string if not returned
