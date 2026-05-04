import tkinter as tk
import sys
import os

# Add the project root to sys.path so we can import 'app' as a package
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))

from app.views.login import LoginView
from app.views.dashboard import DashboardView
from app.utils.style import setup_theme

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("School Management System")
        self.geometry("1000x700")
        self.configure(bg="#F4F7F6")
        
        # Setup modern theme
        setup_theme(self)
        
        self.current_frame = None
        self.show_login()

    def show_login(self):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = LoginView(self, on_login_success=self.show_dashboard)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

    def show_dashboard(self):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = DashboardView(self, on_logout=self.show_login)
        self.current_frame.pack(fill=tk.BOTH, expand=True)

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()
