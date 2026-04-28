import tkinter as tk
from tkinter import ttk, messagebox
from app.services.lending_service import LendingService
from app.utils.style import *

class BookLendingView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.init_ui()
        
    def init_ui(self):
        from app.views.dashboard import Dashboard
        top_frame = tk.Frame(self, bg=BG_COLOR)
        top_frame.pack(fill="x", pady=10, padx=10)
        tk.Button(top_frame, text="Back to Dashboard", **BUTTON_STYLE, command=lambda: self.controller.show_frame(Dashboard)).pack(side="left")
        tk.Label(top_frame, text="Lend Book", font=FONT_TITLE, bg=BG_COLOR, fg=PRIMARY_COLOR).pack(side="left", padx=50)

        content_frame = tk.Frame(self, bg=BG_COLOR)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        form_frame = tk.LabelFrame(content_frame, text="Lend Book to Member", bg=BG_COLOR, font=FONT_SUBTITLE)
        form_frame.pack(fill="x", pady=10)
        
        tk.Label(form_frame, text="Select Book ID", bg=BG_COLOR).grid(row=0, column=0, padx=5, pady=5)
        self.ent_book_id = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_book_id.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Select Member ID", bg=BG_COLOR).grid(row=1, column=0, padx=5, pady=5)
        self.ent_member_id = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_member_id.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Button(form_frame, text="Lend Book", **BUTTON_STYLE, command=self.lend_book).grid(row=2, column=0, columnspan=2, pady=10)

        lbl_info = tk.Label(content_frame, text="Note: Use 'Inventory Reports' to view Book and Member IDs", font=FONT_SMALL, bg=BG_COLOR, fg="grey")
        lbl_info.pack(pady=5)
        
        tk.Label(content_frame, text="Active Loans", font=FONT_SUBTITLE, bg=BG_COLOR).pack(anchor="w", pady=5)
        columns = ("lending_id", "book_title", "member", "lend_date", "due_date")
        self.tree = ttk.Treeview(content_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.title().replace("_", " "))
            self.tree.column(col, width=120)
        self.tree.pack(fill="both", expand=True)
        
        self.bind("<Visibility>", lambda e: self.load_data())

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        lendings = LendingService.get_active_lendings()
        for l in lendings:
            member_name = f"{l['first_name']} {l['last_name']}"
            self.tree.insert("", "end", values=(l['id'], l['title'], member_name, l['lend_date'], l['due_date']))

    def lend_book(self):
        book_id = self.ent_book_id.get()
        member_id = self.ent_member_id.get()
        
        if not (book_id and member_id):
            messagebox.showwarning("Warning", "All fields are required")
            return
            
        success, msg = LendingService.lend_book(book_id, member_id)
        if success:
            messagebox.showinfo("Success", msg)
            self.ent_book_id.delete(0, tk.END)
            self.ent_member_id.delete(0, tk.END)
            self.load_data()
        else:
            messagebox.showerror("Error", msg)
