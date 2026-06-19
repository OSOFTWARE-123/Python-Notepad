import customtkinter as ctk
import tkinter as tk

class CTkSpinbox(ctk.CTkFrame):
    def __init__(
        self,
        master,
        min_value=0,
        max_value=100,
        variable=None,
        step=1,
        command=None,
        **kwargs
    ):
        super().__init__(master, **kwargs)

        self.min_value = min_value
        self.max_value = max_value
        self.step = step
        self.command = command

        if variable is None:
            self.variable = tk.IntVar(value=min_value)
        else:
            self.variable = variable

        self.minus_button = ctk.CTkButton(
            self,
            text="-",
            width=30,
            command=self.decrease
        )
        self.minus_button.pack(side="left")

        self.entry = ctk.CTkEntry(
            self,
            width=60,
            justify="center"
        )
        self.entry.pack(side="left")

        self.plus_button = ctk.CTkButton(
            self,
            text="+",
            width=30,
            command=self.increase
        )
        self.plus_button.pack(side="left")

        self.update_entry()

        self.entry.bind("<Return>", self.update_variable)
        self.entry.bind("<FocusOut>", self.update_variable)

    def _run_command(self):
        if self.command is not None:
            self.command()

    def update_entry(self):
        self.entry.delete(0, "end")
        self.entry.insert(0, str(self.variable.get()))

    def update_variable(self, event=None):
        try:
            value = int(self.entry.get())

            if value < self.min_value:
                value = self.min_value
            elif value > self.max_value:
                value = self.max_value

            self.variable.set(value)
            self._run_command()

        except ValueError:
            pass

        self.update_entry()

    def increase(self):
        value = self.variable.get()

        if value + self.step <= self.max_value:
            self.variable.set(value + self.step)
            self.update_entry()
            self._run_command()

    def decrease(self):
        value = self.variable.get()

        if value - self.step >= self.min_value:
            self.variable.set(value - self.step)
            self.update_entry()
            self._run_command()

    def get(self):
        return self.variable.get()

    def set(self, value):
        if self.min_value <= value <= self.max_value:
            self.variable.set(value)
            self.update_entry()
            self._run_command()