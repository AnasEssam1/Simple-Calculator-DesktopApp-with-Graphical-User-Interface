# Main.py

import tkinter as tk
import Operators

# Window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x420")
root.resizable(True, True)

# Icon (put any .ico file here)
root.iconbitmap("icon.ico")

# Display Variable
display_var = tk.StringVar(value="0")
Operators.set_display(display_var)

# Main Frame
main_frame = tk.Frame(root)
main_frame.grid(sticky="nsew")
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

# Display Label
display = tk.Label(
    main_frame,
    textvariable=display_var,
    font=("Arial", 24),
    anchor="e",
    bg="black",
    fg="white",
    padx=10,
    pady=20
)

display.grid(row=0, column=0, columnspan=4, sticky="nsew")



# Button Style
btn_font = ("Arial", 16, "bold")

# Buttons
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("÷", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("×", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("±", 4, 2), ("+", 4, 3),
]

for text, row, col in buttons:
    action = (
        Operators.toggle_sign if text == "±"
        else lambda t=text: Operators.add_value(t)
    )

    tk.Button(
        main_frame,
        text=text,
        fg="white",
        font=btn_font,
        bg="#48474F",
        command=action
    ).grid(row=row, column=col, sticky="nsew")

# Equal Button
tk.Button(
    main_frame,
    text="=",
    font=btn_font,
    bg="#4CAF50",
    fg="white",
    command=Operators.calculate
).grid(row=5, column=0, columnspan=3, sticky="nsew")

# Clear Button
tk.Button(
    main_frame,
    text="C",
    font=btn_font,
    bg="#F44336",
    fg="white",
    command=Operators.clear
).grid(row=5, column=3, sticky="nsew")

# Grid Weights
for i in range(6):
    main_frame.grid_rowconfigure(i, weight=1)

for j in range(4):
    main_frame.grid_columnconfigure(j, weight=1)

root.mainloop()
