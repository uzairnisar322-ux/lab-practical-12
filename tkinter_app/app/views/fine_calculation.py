import tkinter as tk
from tkinter import ttk, messagebox
from app.services.lending_service import LendingService
from app.utils.style import *

class FineCalculationView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.init_ui()
        
    def init_ui(self):
        from app.views.dashboard import Dashboard
        top_frame = tk.Frame(self, bg=BG_COLOR)
        top_frame.pack(fill="x", pady=10, padx=10)
        tk.Button(top_frame, text="Back to Dashboard", **BUTTON_STYLE, command=lambda: self.controller.show_frame(Dashboard)).pack(side="left")
        tk.Label(top_frame, text="Fines Management", font=FONT_TITLE, bg=BG_COLOR, fg=PRIMARY_COLOR).pack(side="left", padx=50)

        content_frame = tk.Frame(self, bg=BG_COLOR)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        controls_frame = tk.Frame(content_frame, bg=BG_COLOR)
        controls_frame.pack(fill="x", pady=5)
        
        tk.Button(controls_frame, text="Pay Selected Fine", **BUTTON_STYLE, command=self.pay_fine).pack(side="left")

        tk.Label(content_frame, text="Unpaid Fines", font=FONT_SUBTITLE, bg=BG_COLOR).pack(anchor="w", pady=5)
        
        columns = ("fine_id", "member_name", "book_title", "amount", "return_date")
        self.tree = ttk.Treeview(content_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.title().replace("_", " "))
            self.tree.column(col, width=120)
        self.tree.pack(fill="both", expand=True)
        
        self.bind("<Visibility>", lambda e: self.load_data())

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        fines = LendingService.get_unpaid_fines()
        for f in fines:
            member_name = f"{f['first_name']} {f['last_name']}"
            self.tree.insert("", "end", values=(f['fine_id'], member_name, f['title'], f"${f['amount']:.2f}", f['return_date']))

    def pay_fine(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a fine to pay")
            return
            
        item = self.tree.item(selected[0])
        fine_id = item['values'][0]
        
        if messagebox.askyesno("Confirm", "Mark this fine as paid?"):
            success, msg = LendingService.pay_fine(fine_id)
            if success:
                messagebox.showinfo("Success", msg)
                self.load_data()
            else:
                messagebox.showerror("Error", msg)
