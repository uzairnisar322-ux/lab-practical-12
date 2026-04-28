import unittest
import tkinter as tk
from app.views.dashboard import Dashboard

class TestDashboard(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.controller = tk.Tk()
        self.controller.show_frame = lambda x: None
        self.view = Dashboard(self.root, self.controller)

    def tearDown(self):
        self.root.destroy()
        self.controller.destroy()

    def test_ui_initialization(self):
        self.assertIsNotNone(self.view)
