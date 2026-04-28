import tkinter as tk
from app.views.login import LoginView
from app.views.dashboard import Dashboard
from app.views.add_books import BookManagementView
from app.views.member_registration import MemberRegistrationView
from app.views.book_lending import BookLendingView
from app.views.book_return import BookReturnView
from app.views.inventory_reports import InventoryReportsView
from app.views.fine_calculation import FineCalculationView

class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System")
        self.geometry("900x600")
        
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        for F in (LoginView, Dashboard, BookManagementView, MemberRegistrationView, 
                  BookLendingView, BookReturnView, InventoryReportsView, FineCalculationView):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(LoginView)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()

if __name__ == "__main__":
    app = LibraryApp()
    app.mainloop()
