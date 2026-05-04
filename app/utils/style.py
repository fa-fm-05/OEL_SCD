# Modern Premium Color Palette
BG_COLOR = "#F4F7F6"
SIDEBAR_COLOR = "#FFFFFF"
PRIMARY_COLOR = "#4361EE"
PRIMARY_HOVER = "#3A56D4"
TEXT_COLOR = "#2B2D42"
TEXT_LIGHT = "#8D99AE"
ERROR_COLOR = "#EF233C"
SUCCESS_COLOR = "#20BF55"

FONT_MAIN = ("Segoe UI", 11)
FONT_TITLE = ("Segoe UI", 22, "bold")
FONT_HEADER = ("Segoe UI", 14, "bold")
FONT_SMALL = ("Segoe UI", 10)

def setup_theme(root):
    from tkinter import ttk
    style = ttk.Style(root)
    # Use 'clam' theme as a base because it's the most customizable
    style.theme_use('clam')
    
    # Configure Treeview
    style.configure("Treeview",
                    background="#FFFFFF",
                    foreground=TEXT_COLOR,
                    rowheight=40,
                    fieldbackground="#FFFFFF",
                    bordercolor="#E2E8F0",
                    borderwidth=0,
                    font=FONT_MAIN)
    style.map('Treeview', background=[('selected', PRIMARY_COLOR)], foreground=[('selected', 'white')])
    
    # Configure Treeview Heading
    style.configure("Treeview.Heading",
                    background=SIDEBAR_COLOR,
                    foreground=TEXT_LIGHT,
                    font=("Segoe UI", 10, "bold"),
                    borderwidth=0,
                    relief="flat")
    style.map('Treeview.Heading', background=[('active', '#F4F7F6')])
    
    # Configure TEntry
    style.configure("TEntry",
                    fieldbackground="#F8F9FA",
                    borderwidth=1,
                    bordercolor="#E2E8F0",
                    lightcolor="#F8F9FA",
                    darkcolor="#F8F9FA",
                    padding=10)
    
    # Configure TButton
    style.configure("Primary.TButton",
                    background=PRIMARY_COLOR,
                    foreground="white",
                    font=("Segoe UI", 11, "bold"),
                    borderwidth=0,
                    padding=10,
                    focuscolor=PRIMARY_COLOR)
    style.map("Primary.TButton", background=[('active', PRIMARY_HOVER)])

    style.configure("Danger.TButton",
                    background=ERROR_COLOR,
                    foreground="white",
                    font=("Segoe UI", 11, "bold"),
                    borderwidth=0,
                    padding=10)
    style.map("Danger.TButton", background=[('active', '#D90429')])
