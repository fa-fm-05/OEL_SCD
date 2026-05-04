import tkinter as tk
from tkinter import ttk, messagebox
from app.services.auth import AuthService
from app.utils.style import *

class LoginView(tk.Frame):
    def __init__(self, parent, on_login_success):
        super().__init__(parent, bg=BG_COLOR)
        self.parent = parent
        self.on_login_success = on_login_success
        self.auth_service = AuthService()

        self._build_ui()

    def _build_ui(self):
        # Center card frame
        card = tk.Frame(self, bg=SIDEBAR_COLOR, padx=50, pady=50, highlightbackground="#E2E8F0", highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Logo / Title
        title = tk.Label(card, text="Welcome Back", font=FONT_TITLE, bg=SIDEBAR_COLOR, fg=TEXT_COLOR)
        title.pack(pady=(0, 5))
        
        subtitle = tk.Label(card, text="Please sign in to your account", font=FONT_MAIN, bg=SIDEBAR_COLOR, fg=TEXT_LIGHT)
        subtitle.pack(pady=(0, 30))

        # Username
        user_frame = tk.Frame(card, bg=SIDEBAR_COLOR)
        user_frame.pack(fill=tk.X, pady=(0, 15))
        tk.Label(user_frame, text="Username", font=FONT_SMALL, bg=SIDEBAR_COLOR, fg=TEXT_LIGHT).pack(anchor="w")
        self.username_entry = ttk.Entry(user_frame, font=FONT_MAIN, width=35)
        self.username_entry.pack(fill=tk.X, pady=(5, 0))
        self.username_entry.insert(0, "admin") # Helper placeholder

        # Password
        pass_frame = tk.Frame(card, bg=SIDEBAR_COLOR)
        pass_frame.pack(fill=tk.X, pady=(0, 30))
        tk.Label(pass_frame, text="Password", font=FONT_SMALL, bg=SIDEBAR_COLOR, fg=TEXT_LIGHT).pack(anchor="w")
        self.password_entry = ttk.Entry(pass_frame, font=FONT_MAIN, show="*", width=35)
        self.password_entry.pack(fill=tk.X, pady=(5, 0))
        self.password_entry.insert(0, "admin") # Helper placeholder

        # Login Button
        login_btn = ttk.Button(card, text="Sign In", style="Primary.TButton", command=self.handle_login)
        login_btn.pack(fill=tk.X, pady=(0, 10))

    def handle_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if self.auth_service.login(username, password):
            self.on_login_success()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")
