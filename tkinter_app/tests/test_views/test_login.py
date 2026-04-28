import unittest
import tkinter as tk
from app.views.login import LoginView

class TestLoginView(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.controller = tk.Tk()
        self.controller.show_frame = lambda x: None
        self.view = LoginView(self.root, self.controller)

    def tearDown(self):
        self.root.destroy()
        self.controller.destroy()

    def test_ui_elements(self):
        self.assertIsNotNone(self.view.entry_user)
        self.assertIsNotNone(self.view.entry_pwd)
