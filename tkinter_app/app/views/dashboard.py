import tkinter as tk
from app.utils.style import *
from app.views.add_books import BookManagementView
from app.views.member_registration import MemberRegistrationView
from app.views.book_lending import BookLendingView
from app.views.book_return import BookReturnView
from app.views.inventory_reports import InventoryReportsView
from app.views.fine_calculation import FineCalculationView

class Dashboard(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.init_ui()

    def init_ui(self):
        lbl_title = tk.Label(self, text="Admin Dashboard", font=FONT_TITLE, bg=BG_COLOR, fg=PRIMARY_COLOR)
        lbl_title.pack(pady=20)
        
        btn_frame = tk.Frame(self, bg=BG_COLOR)
        btn_frame.pack(pady=10)
        
        buttons = [
            ("Manage Books", BookManagementView),
            ("Manage Members", MemberRegistrationView),
            ("Lend Book", BookLendingView),
            ("Return Book", BookReturnView),
            ("Inventory Reports", InventoryReportsView),
            ("Fines Management", FineCalculationView),
            ("Logout", "Logout")
        ]
        
        for text, view_class in buttons:
            if view_class == "Logout":
                btn = tk.Button(btn_frame, text=text, width=20, **BUTTON_STYLE, command=self.logout)
            else:
                btn = tk.Button(btn_frame, text=text, width=20, **BUTTON_STYLE, 
                              command=lambda vc=view_class: self.controller.show_frame(vc))
            btn.pack(pady=10)

    def logout(self):
        from app.views.login import LoginView
        self.controller.show_frame(LoginView)
