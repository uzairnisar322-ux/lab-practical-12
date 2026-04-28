import tkinter as tk
from tkinter import ttk, messagebox
from app.services.member_service import MemberService
from app.utils.style import *

class MemberRegistrationView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.init_ui()
        
    def init_ui(self):
        from app.views.dashboard import Dashboard
        top_frame = tk.Frame(self, bg=BG_COLOR)
        top_frame.pack(fill="x", pady=10, padx=10)
        tk.Button(top_frame, text="Back to Dashboard", **BUTTON_STYLE, command=lambda: self.controller.show_frame(Dashboard)).pack(side="left")
        tk.Label(top_frame, text="Member Registration", font=FONT_TITLE, bg=BG_COLOR, fg=PRIMARY_COLOR).pack(side="left", padx=50)

        content_frame = tk.Frame(self, bg=BG_COLOR)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        form_frame = tk.LabelFrame(content_frame, text="Register Member", bg=BG_COLOR, font=FONT_SUBTITLE)
        form_frame.pack(fill="x", pady=10)
        
        tk.Label(form_frame, text="First Name", bg=BG_COLOR).grid(row=0, column=0, padx=5, pady=5)
        self.ent_fname = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_fname.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Last Name", bg=BG_COLOR).grid(row=0, column=2, padx=5, pady=5)
        self.ent_lname = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_lname.grid(row=0, column=3, padx=5, pady=5)
        
        tk.Label(form_frame, text="Email", bg=BG_COLOR).grid(row=1, column=0, padx=5, pady=5)
        self.ent_email = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_email.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Phone", bg=BG_COLOR).grid(row=1, column=2, padx=5, pady=5)
        self.ent_phone = tk.Entry(form_frame, **ENTRY_STYLE)
        self.ent_phone.grid(row=1, column=3, padx=5, pady=5)
        
        tk.Button(form_frame, text="Register", **BUTTON_STYLE, command=self.register_member).grid(row=2, column=0, columnspan=2, pady=10)
        tk.Button(form_frame, text="Delete Selected", **BUTTON_STYLE, command=self.delete_member).grid(row=2, column=2, columnspan=2, pady=10)

        columns = ("id", "first_name", "last_name", "email", "phone", "registration_date")
        self.tree = ttk.Treeview(content_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.title().replace("_", " "))
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True)
        
        self.bind("<Visibility>", lambda e: self.load_data())

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        members = MemberService.get_all_members()
        for m in members:
            self.tree.insert("", "end", values=(m.id, m.first_name, m.last_name, m.email, m.phone, m.registration_date))

    def register_member(self):
        fname = self.ent_fname.get()
        lname = self.ent_lname.get()
        email = self.ent_email.get()
        phone = self.ent_phone.get()
        
        if not (fname and lname and email and phone):
            messagebox.showwarning("Warning", "All fields are required")
            return
            
        success, msg = MemberService.add_member(fname, lname, email, phone)
        if success:
            messagebox.showinfo("Success", msg)
            self.load_data()
            self.ent_fname.delete(0, tk.END)
            self.ent_lname.delete(0, tk.END)
            self.ent_email.delete(0, tk.END)
            self.ent_phone.delete(0, tk.END)
        else:
            messagebox.showerror("Error", msg)
            
    def delete_member(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a member to delete")
            return
            
        item = self.tree.item(selected[0])
        member_id = item['values'][0]
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this member?"):
            success, msg = MemberService.delete_member(member_id)
            if success:
                messagebox.showinfo("Success", msg)
                self.load_data()
            else:
                messagebox.showerror("Error", msg)
