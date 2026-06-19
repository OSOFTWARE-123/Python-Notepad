import os
from customtkinter import *
from tkinter import Menu
from tkinter import filedialog, colorchooser, font
from tkinter.messagebox import *
from tkinter.filedialog import *
import customspinbox as csb
import custommenubar as cmb

set_default_color_theme("dark-blue")
set_appearance_mode("system")

def change_color():
    color = colorchooser.askcolor(title="Pick a color")
    text_area.config(fg=color[1])

def change_font(*args):
    text_area.configure(
        font=(font_name.get(), int(font_size.get()))
    ) 

def new_file():
    window.title("Untitled - NOTePad")
    text_area.delete(1.0, END)

def open_file():
    file = askopenfilename(defaultextension=".txt", filetypes=[("All Files", "*.*"), 
                                                                ("Text Documents", "*.txt")])
    
    try:
        window.title(os.path.basename(file) + " - NOTePad")
        text_area.delete(1.0, END)
        
        file = open(file, "r")
        text_area.insert(1.0, file.read())
        
    except Exception as e:
        print(e)
        showerror("Error", "Could not open file")
    
    finally:
        file.close()

def save_file():
    file = filedialog.asksaveasfilename(initialfile="Untitled.txt", defaultextension=".txt", filetypes=[("All Files", "*.*"),
                                                                                                    ("Text Documents", "*.txt")])
    
    if file is None:
        return
    
    else:
        try:
            window.title(os.path.basename(file) + " - NOTePad")
            file = open(file, "w")
            file.write(text_area.get(1.0, END))
        
        except Exception as e:
            print(e)
            showerror("Error", "Could not save file")
        
        finally:
            file.close()

def cut():
    text_area.event_generate("<<Cut>>")

def copy():
    text_area.event_generate("<<Copy>>")

def paste():
    text_area.event_generate("<<Paste>>")

def about():
    showinfo("NOTePad", "This is a simple NOTePad application built using Python and Tkinter. It allows you to create, open, and save text files, as well as customize the font and color of the text. Enjoy using NOTePad! \n\nCreated by: OSOftware")

def quit():
    window.destroy()

window = CTk()
window.title("NOTePad")
file = None

window_width = 800
width_height = 600
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (width_height / 2))
window.geometry(f"{window_width}x{width_height}+{x}+{y}")

font_name = StringVar(window)
font_name.set("JetBrains Mono")

font_size = IntVar(window)
font_size.set(25)

text_area = CTkTextbox(window, font=(font_name.get(), font_size.get()))

scroll_bar = CTkScrollbar(window, command=text_area.yview)
window.grid_rowconfigure(0, weight=0)
window.grid_rowconfigure(2, weight=1)
window.grid_columnconfigure(0, weight=1)
text_area.grid(row=2, column=0, sticky="nsew", pady=0, padx=0)

frame = CTkFrame(window)
frame.grid(row=1, column=0, sticky="ew", pady=5)

color_button = CTkButton(frame, text="Change Color", command=change_color)
color_button.grid(row=0, column=0, padx=(0, 5))

font_box = CTkOptionMenu(frame, variable=font_name, values=font.families(), command=change_font)
font_box.grid(row=0, column=1, padx=5)

size_box = csb.CTkSpinbox(frame, min_value=1, max_value=100, variable=font_size, command=change_font)
size_box.grid(row=0, column=2, padx=5)

menu_bar = cmb.CTkMenuBar(window)
menu_bar.grid(row=0, column=0, sticky="ew")

# make layout work properly
window.grid_rowconfigure(1, weight=0)
window.grid_columnconfigure(0, weight=1)

# ---------------- FILE ----------------
file_menu = menu_bar.add_menu("File")
file_menu.add_command("New", new_file)
file_menu.add_command("Open", open_file)
file_menu.add_command("Save", save_file)
file_menu.add_separator()
file_menu.add_command("Exit", window.destroy)

# ---------------- EDIT ----------------
edit_menu = menu_bar.add_menu("Edit")
edit_menu.add_command("Cut", cut)
edit_menu.add_command("Copy", copy)
edit_menu.add_command("Paste", paste)

# ---------------- HELP ----------------
help_menu = menu_bar.add_menu("Help")
help_menu.add_command("About", about)


window.mainloop()