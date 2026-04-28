import tkinter as tk
from tkinter import messagebox
from app.services.auth import login_user
from app.utils.style import *
from app.views.dashboard import Dashboard

class LoginView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.init_ui()

    def init_ui(self):
        frame = tk.Frame(self, bg=BG_COLOR)
        frame.place(relx=0.5, rely=0.5, anchor="center")
        
        lbl_title = tk.Label(frame, text="Library Management System", font=FONT_TITLE, bg=BG_COLOR, fg=PRIMARY_COLOR)
        lbl_title.pack(pady=20)
        
        lbl_user = tk.Label(frame, text="Username", font=FONT_NORMAL, bg=BG_COLOR, fg=FG_COLOR)
        lbl_user.pack(anchor="w")
        self.entry_user = tk.Entry(frame, **ENTRY_STYLE)
        self.entry_user.pack(fill="x", pady=5)
        
        lbl_pwd = tk.Label(frame, text="Password", font=FONT_NORMAL, bg=BG_COLOR, fg=FG_COLOR)
        lbl_pwd.pack(anchor="w")
        self.entry_pwd = tk.Entry(frame, show="*", **ENTRY_STYLE)
        self.entry_pwd.pack(fill="x", pady=5)
        
        btn_login = tk.Button(frame, text="Login", command=self.do_login, **BUTTON_STYLE)
        btn_login.pack(pady=20, fill="x")

    def do_login(self):
        username = self.entry_user.get()
        password = self.entry_pwd.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
            
        user = login_user(username, password)
        if user:
            messagebox.showinfo("Success", f"Welcome {user.username}!")
            self.entry_user.delete(0, tk.END)
            self.entry_pwd.delete(0, tk.END)
            self.controller.show_frame(Dashboard)
        else:
            messagebox.showerror("Error", "Invalid credentials")
