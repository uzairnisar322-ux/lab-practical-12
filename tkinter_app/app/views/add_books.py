import tkinter as tk
from tkinter import ttk, messagebox
from app.services.book_service import BookService
from app.utils.style import *

class BookManagementView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.init_ui()
        
    def init_ui(self):
        from app.views.dashboard import Dashboard
        top_frame = tk.Frame(self, bg=BG_COLOR)
        top_frame.pack(fill="x", pady=10, padx=10)
        btn_back = tk.Button(top_frame, text="Back to Dashboard", **BUTTON_STYLE, command=lambda: self.controller.show_frame(Dashboard))
        btn_back.pack(side="left")
        lbl_title = tk.Label(top_frame, text="Book Management", font=FONT_TITLE, bg=BG_COLOR, fg=PRIMARY_COLOR)
        lbl_title.pack(side="left", padx=50)

        content_frame = tk.Frame(self, bg=BG_COLOR)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        form_frame = tk.LabelFrame(content_frame, text="Add/Update Book", bg=BG_COLOR, font=FONT_SUBTITLE)
        form_frame.pack(fill="x", pady=10)
        
        tk.Label(form_frame, text="Title", bg=BG_COLOR).grid(row=0, column=0, padx=5, pady=5)
        self.ent_title = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_title.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Author", bg=BG_COLOR).grid(row=0, column=2, padx=5, pady=5)
        self.ent_author = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_author.grid(row=0, column=3, padx=5, pady=5)
        
        tk.Label(form_frame, text="ISBN", bg=BG_COLOR).grid(row=1, column=0, padx=5, pady=5)
        self.ent_isbn = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_isbn.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Quantity", bg=BG_COLOR).grid(row=1, column=2, padx=5, pady=5)
        self.ent_quantity = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_quantity.grid(row=1, column=3, padx=5, pady=5)
        
        btn_add = tk.Button(form_frame, text="Add Book", **BUTTON_STYLE, command=self.add_book)
        btn_add.grid(row=2, column=0, columnspan=2, pady=10)
        
        btn_delete = tk.Button(form_frame, text="Delete Selected", **BUTTON_STYLE, command=self.delete_book)
        btn_delete.grid(row=2, column=2, columnspan=2, pady=10)

        columns = ("id", "title", "author", "isbn", "quantity", "available")
        self.tree = ttk.Treeview(content_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.title())
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True)
        
        self.bind("<Visibility>", lambda e: self.load_data())

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        books = BookService.get_all_books()
        for b in books:
            self.tree.insert("", "end", values=(b.id, b.title, b.author, b.isbn, b.quantity, b.available_quantity))

    def add_book(self):
        title = self.ent_title.get()
        author = self.ent_author.get()
        isbn = self.ent_isbn.get()
        qty = self.ent_quantity.get()
        
        if not (title and author and isbn and qty):
            messagebox.showwarning("Warning", "All fields are required")
            return
            
        try:
            qty = int(qty)
        except ValueError:
            messagebox.showwarning("Warning", "Quantity must be a number")
            return
            
        success, msg = BookService.add_book(title, author, isbn, qty)
        if success:
            messagebox.showinfo("Success", msg)
            self.load_data()
            self.ent_title.delete(0, tk.END)
            self.ent_author.delete(0, tk.END)
            self.ent_isbn.delete(0, tk.END)
            self.ent_quantity.delete(0, tk.END)
        else:
            messagebox.showerror("Error", msg)

    def delete_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a book to delete")
            return
            
        item = self.tree.item(selected[0])
        book_id = item['values'][0]
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this book?"):
            success, msg = BookService.delete_book(book_id)
            if success:
                messagebox.showinfo("Success", msg)
                self.load_data()
            else:
                messagebox.showerror("Error", msg)
