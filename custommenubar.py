import customtkinter as ctk

class CTkMenu(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)

        self.withdraw()
        self.overrideredirect(True)

        self.frame = ctk.CTkFrame(self)
        self.frame.pack(fill="both", expand=True)

        self.row = 0
        
        self.bind("<FocusOut>", lambda e: self.withdraw())
        self.is_open = False

    def add_command(self, label, command):
        btn = ctk.CTkButton(
            self.frame,
            text=label,
            anchor="w",
            fg_color="transparent",
            command=lambda: [command(), self.withdraw()]
        )

        btn.grid(
            row=self.row,
            column=0,
            sticky="ew",
            padx=2,
            pady=0
        )

        self.row += 1

    def popup(self, x, y):
        self.geometry(f"+{x}+{y}")
        self.deiconify()
        self.lift()
        self.focus_force()
        self.is_open = True
        
    def hide(self):
        self.withdraw()
        self.is_open = False
        
    def add_separator(self):
        sep = ctk.CTkFrame(
            self.frame,
            height=2,
            fg_color=("gray70", "gray30")
        )
    
        sep.grid(
            row=self.row,
            column=0,
            sticky="ew",
            padx=5,
            pady=0
        )
    
        self.row += 1
        
class CTkMenuBar(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.column = 0
        self.menus = []

    def add_menu(self, text):
        menu = CTkMenu(self)

        button = ctk.CTkButton(
            self,
            text=text,
            width=60
        )

        button.grid(
            row=0,
            column=self.column,
            padx=2,
            pady=0
        )

        self.column += 1
        self.menus.append(menu)

        def show_menu():
            # Close all other menus
            for m in self.menus:
                if m != menu:
                    m.hide()

            # Toggle this menu
            if menu.is_open:
                menu.hide()
            else:
                x = button.winfo_rootx()
                y = button.winfo_rooty() + button.winfo_height()

                menu.popup(x, y)

        button.configure(command=show_menu)

        return menu