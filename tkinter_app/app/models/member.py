from dataclasses import dataclass
from datetime import date

@dataclass
class Member:
    id: int
    first_name: str
    last_name: str
    email: str
    phone: str
    registration_date: date
