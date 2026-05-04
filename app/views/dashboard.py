import tkinter as tk
from tkinter import ttk, messagebox
from app.models.user import UserModel
from app.utils.style import *

class DashboardView(tk.Frame):
    def __init__(self, parent, on_logout):
        super().__init__(parent, bg=BG_COLOR)
        self.parent = parent
        self.on_logout = on_logout
        self.db = UserModel()
        self.frames = {}
        self.nav_buttons = {}
        
        # Enterprise Entities configuration: table_name: (Title, fields)
        self.entities = {
            "students": ("Students", [("name", "Full Name"), ("email", "Email Address"), ("grade", "Grade / Class")]),
            "faculty": ("Faculty", [("name", "Full Name"), ("department", "Department"), ("email", "Email Address")]),
            "staff": ("Staff", [("name", "Full Name"), ("role", "Job Role"), ("phone", "Phone Number")]),
            "classes": ("Classes", [("class_name", "Class Name"), ("subject", "Subject"), ("section", "Section")]),
            "rooms": ("Rooms", [("room_number", "Room Number"), ("capacity", "Capacity"), ("building", "Building")]),
            "users": ("Administration", [("username", "Username"), ("role", "Role (Admin/Principal)"), ("status", "Status")])
        }

        self._build_sidebar()
        
        self.page_container = tk.Frame(self, bg=BG_COLOR)
        self.page_container.grid(row=0, column=1, sticky="nsew", padx=30, pady=30)
        self.page_container.rowconfigure(0, weight=1)
        self.page_container.columnconfigure(0, weight=1)

        self._build_overview_page()
        for table, config in self.entities.items():
            self._build_crud_page(table, config[0], config[1])
            
        self.show_page("overview")

    def _build_sidebar(self):
        self.rowconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

        sidebar = tk.Frame(self, bg=SIDEBAR_COLOR, width=240, highlightbackground="#E2E8F0", highlightthickness=1)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)

        logo_frame = tk.Frame(sidebar, bg=SIDEBAR_COLOR, pady=20)
        logo_frame.pack(fill=tk.X)
        tk.Label(logo_frame, text="EduSys", font=("Segoe UI", 24, "bold"), bg=SIDEBAR_COLOR, fg=PRIMARY_COLOR).pack()
        tk.Label(logo_frame, text="Enterprise SMS", font=FONT_SMALL, bg=SIDEBAR_COLOR, fg=TEXT_LIGHT).pack()

        menu_frame = tk.Frame(sidebar, bg=SIDEBAR_COLOR, padx=15)
        menu_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.nav_buttons["overview"] = tk.Button(menu_frame, text=" Overview", font=FONT_MAIN, bg=PRIMARY_COLOR, fg="white", 
                                  relief="flat", anchor="w", padx=20, pady=8, cursor="hand2", command=lambda: self.show_page("overview"))
        self.nav_buttons["overview"].pack(fill=tk.X, pady=2)

        for table, config in self.entities.items():
            btn = tk.Button(menu_frame, text=f" {config[0]}", font=FONT_MAIN, bg=SIDEBAR_COLOR, fg=TEXT_COLOR, 
                            relief="flat", anchor="w", padx=20, pady=8, cursor="hand2", command=lambda t=table: self.show_page(t))
            btn.pack(fill=tk.X, pady=2)
            self.nav_buttons[table] = btn
        
        logout_btn = tk.Button(menu_frame, text=" Logout", font=FONT_MAIN, bg=SIDEBAR_COLOR, fg=ERROR_COLOR, 
                               relief="flat", anchor="w", padx=20, pady=8, cursor="hand2", command=self.on_logout)
        logout_btn.pack(side=tk.BOTTOM, fill=tk.X, pady=20)

    def show_page(self, page_name):
        for name, btn in self.nav_buttons.items():
            if name == page_name:
                btn.config(bg=PRIMARY_COLOR, fg="white")
            else:
                btn.config(bg=SIDEBAR_COLOR, fg=TEXT_COLOR)
                
        if page_name == "overview":
            self.update_overview_stats()
        else:
            self.load_crud_data(page_name)

        self.frames[page_name].tkraise()

    def _build_overview_page(self):
        frame = tk.Frame(self.page_container, bg=BG_COLOR)
        self.frames["overview"] = frame
        frame.grid(row=0, column=0, sticky="nsew")

        tk.Label(frame, text="Enterprise Dashboard", font=FONT_TITLE, bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor="w", pady=(0, 20))

        stats_frame = tk.Frame(frame, bg=BG_COLOR)
        stats_frame.pack(fill=tk.X, pady=10)
        
        self.stat_labels = {}
        
        # We will build small stat cards
        for key, title in [("students", "Students Enrolled"), ("faculty", "Faculty Members"), ("classes", "Active Classes"), ("rooms", "Campus Rooms")]:
            card = tk.Frame(stats_frame, bg=SIDEBAR_COLOR, padx=20, pady=20, highlightbackground="#E2E8F0", highlightthickness=1)
            card.pack(side=tk.LEFT, padx=(0, 15), expand=True, fill=tk.BOTH)
            tk.Label(card, text=title, font=FONT_SMALL, bg=SIDEBAR_COLOR, fg=TEXT_LIGHT).pack(anchor="w")
            lbl = tk.Label(card, text="0", font=("Segoe UI", 28, "bold"), bg=SIDEBAR_COLOR, fg=PRIMARY_COLOR)
            lbl.pack(anchor="w")
            self.stat_labels[key] = lbl

    def update_overview_stats(self):
        for key, lbl in self.stat_labels.items():
            records = self.db.read_records(key)
            lbl.config(text=str(len(records)))

    def _build_crud_page(self, table_name, title, fields):
        frame = tk.Frame(self.page_container, bg=BG_COLOR)
        self.frames[table_name] = frame
        frame.grid(row=0, column=0, sticky="nsew")
        frame.rowconfigure(2, weight=1)
        frame.columnconfigure(0, weight=1)

        tk.Label(frame, text=f"Manage {title}", font=FONT_TITLE, bg=BG_COLOR, fg=TEXT_COLOR).grid(row=0, column=0, sticky="ew", pady=(0, 20))

        form_card = tk.Frame(frame, bg=SIDEBAR_COLOR, padx=25, pady=25, highlightbackground="#E2E8F0", highlightthickness=1)
        form_card.grid(row=1, column=0, sticky="ew", pady=(0, 20))

        fields_frame = tk.Frame(form_card, bg=SIDEBAR_COLOR)
        fields_frame.pack(fill=tk.X, pady=(0, 20))
        
        entries = {}
        for i, (col, label_text) in enumerate(fields):
            fields_frame.columnconfigure(i, weight=1)
            f = tk.Frame(fields_frame, bg=SIDEBAR_COLOR)
            f.grid(row=0, column=i, sticky="ew", padx=(0, 10))
            tk.Label(f, text=label_text, font=FONT_SMALL, bg=SIDEBAR_COLOR, fg=TEXT_LIGHT).pack(anchor="w")
            entry = ttk.Entry(f, font=FONT_MAIN)
            entry.pack(fill=tk.X, pady=(5, 0))
            entries[col] = entry
            
        frame.entries = entries
        frame.selected_id = None

        actions_frame = tk.Frame(form_card, bg=SIDEBAR_COLOR)
        actions_frame.pack(fill=tk.X)

        ttk.Button(actions_frame, text="Save Record", style="Primary.TButton", command=lambda: self.crud_add(table_name)).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(actions_frame, text="Update Record", style="Primary.TButton", command=lambda: self.crud_update(table_name)).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(actions_frame, text="Delete Record", style="Danger.TButton", command=lambda: self.crud_delete(table_name)).pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(actions_frame, text="Clear Form", font=FONT_MAIN, bg=SIDEBAR_COLOR, fg=TEXT_LIGHT, relief="flat", cursor="hand2", command=lambda: self.crud_clear(table_name)).pack(side=tk.LEFT)

        # Table Card
        table_card = tk.Frame(frame, bg=SIDEBAR_COLOR, padx=1, pady=1, highlightbackground="#E2E8F0", highlightthickness=1)
        table_card.grid(row=2, column=0, sticky="nsew")
        table_card.rowconfigure(0, weight=1)
        table_card.columnconfigure(0, weight=1)

        columns = ["ID"] + [f[0] for f in fields]
        tree = ttk.Treeview(table_card, columns=columns, show="headings", style="Treeview")
        frame.tree = tree
        
        tree.heading("ID", text="  ID", anchor="w")
        tree.column("ID", width=50, anchor="w")
        for col, lbl in fields:
            tree.heading(col, text=f"  {lbl}", anchor="w")
            tree.column(col, width=200, anchor="w")
        
        tree.grid(row=0, column=0, sticky="nsew")
        tree.bind("<ButtonRelease-1>", lambda e, t=table_name: self.crud_select(t))

        scrollbar = ttk.Scrollbar(table_card, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

    def load_crud_data(self, table_name):
        frame = self.frames[table_name]
        for item in frame.tree.get_children():
            frame.tree.delete(item)
        records = self.db.read_records(table_name)
        fields = self.entities[table_name][1]
        for rec in records:
            vals = [f"  {rec['id']}"] + [f"  {rec[f[0]]}" for f in fields]
            frame.tree.insert("", tk.END, values=vals)

    def crud_add(self, table_name):
        frame = self.frames[table_name]
        data = {col: entry.get().strip() for col, entry in frame.entries.items()}
        if all(data.values()):
            success, msg = self.db.create_record(table_name, data)
            if success:
                self.load_crud_data(table_name)
                self.crud_clear(table_name)
                messagebox.showinfo("Success", f"Record successfully added to {table_name}!")
            else:
                messagebox.showerror("Error", f"Failed to add.\n{msg}")
        else:
            messagebox.showwarning("Warning", "All fields are required.")

    def crud_select(self, table_name):
        frame = self.frames[table_name]
        selected = frame.tree.selection()
        if selected:
            vals = frame.tree.item(selected[0])['values']
            self.crud_clear(table_name)
            frame.selected_id = str(vals[0]).strip()
            for i, (col, _) in enumerate(self.entities[table_name][1]):
                frame.entries[col].insert(0, str(vals[i+1]).strip())

    def crud_update(self, table_name):
        frame = self.frames[table_name]
        if frame.selected_id:
            data = {col: entry.get().strip() for col, entry in frame.entries.items()}
            if all(data.values()):
                success, msg = self.db.update_record(table_name, frame.selected_id, data)
                if success:
                    self.load_crud_data(table_name)
                    self.crud_clear(table_name)
                    messagebox.showinfo("Success", "Record successfully updated!")
                else:
                    messagebox.showerror("Error", f"Failed to update.\n{msg}")
            else:
                messagebox.showwarning("Warning", "All fields are required.")
        else:
            messagebox.showwarning("Warning", "Please select a record from the table first.")

    def crud_delete(self, table_name):
        frame = self.frames[table_name]
        if frame.selected_id:
            if messagebox.askyesno("Confirm", "Are you sure you want to permanently delete this record?"):
                success, msg = self.db.delete_record(table_name, frame.selected_id)
                if success:
                    self.load_crud_data(table_name)
                    self.crud_clear(table_name)
                    messagebox.showinfo("Success", "Record successfully deleted!")
                else:
                    messagebox.showerror("Error", f"Failed to delete.\n{msg}")
        else:
            messagebox.showwarning("Warning", "Please select a record from the table first.")

    def crud_clear(self, table_name):
        frame = self.frames[table_name]
        frame.selected_id = None
        for entry in frame.entries.values():
            entry.delete(0, tk.END)
