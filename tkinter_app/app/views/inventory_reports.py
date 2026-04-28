import tkinter as tk
from tkinter import ttk
from app.services.book_service import BookService
from app.services.member_service import MemberService
from app.utils.style import *

class InventoryReportsView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.init_ui()
        
    def init_ui(self):
        from app.views.dashboard import Dashboard
        top_frame = tk.Frame(self, bg=BG_COLOR)
        top_frame.pack(fill="x", pady=10, padx=10)
        tk.Button(top_frame, text="Back to Dashboard", **BUTTON_STYLE, command=lambda: self.controller.show_frame(Dashboard)).pack(side="left")
        tk.Label(top_frame, text="Inventory Reports", font=FONT_TITLE, bg=BG_COLOR, fg=PRIMARY_COLOR).pack(side="left", padx=50)

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=20, pady=10)
        
        frame_books = tk.Frame(notebook, bg=BG_COLOR)
        notebook.add(frame_books, text="Books Inventory")
        
        columns_b = ("id", "title", "author", "isbn", "quantity", "available")
        self.tree_books = ttk.Treeview(frame_books, columns=columns_b, show="headings")
        for col in columns_b:
            self.tree_books.heading(col, text=col.title())
        self.tree_books.pack(fill="both", expand=True)
        
        frame_members = tk.Frame(notebook, bg=BG_COLOR)
        notebook.add(frame_members, text="Members List")
        
        columns_m = ("id", "name", "email", "phone")
        self.tree_members = ttk.Treeview(frame_members, columns=columns_m, show="headings")
        for col in columns_m:
            self.tree_members.heading(col, text=col.title())
        self.tree_members.pack(fill="both", expand=True)

        self.bind("<Visibility>", lambda e: self.load_data())

    def load_data(self):
        for item in self.tree_books.get_children():
            self.tree_books.delete(item)
        for b in BookService.get_all_books():
            self.tree_books.insert("", "end", values=(b.id, b.title, b.author, b.isbn, b.quantity, b.available_quantity))
            
        for item in self.tree_members.get_children():
            self.tree_members.delete(item)
        for m in MemberService.get_all_members():
            name = f"{m.first_name} {m.last_name}"
            self.tree_members.insert("", "end", values=(m.id, name, m.email, m.phone))
