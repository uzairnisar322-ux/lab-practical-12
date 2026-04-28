from dataclasses import dataclass

@dataclass
class Book:
    id: int
    title: str
    author: str
    isbn: str
    quantity: int
    available_quantity: int
