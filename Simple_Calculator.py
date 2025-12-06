import tkinter as tk

def button_click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except ZeroDivisionError:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Invalid")

# Main window
root = tk.Tk()
root.title("GUI Calculator")
root.geometry("300x400")

# Entry display
entry = tk.Entry(root, width=20, font=("Arial", 20), bd=10, relief=tk.RIDGE, justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=10)

# Buttons layout
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

# Create all calculator buttons
for (text, row, col) in buttons:
    if text == "=":
        tk.Button(root, text=text, width=10, height=2,
                  command=calculate).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(root, text=text, width=10, height=2,
                  command=lambda value=text: button_click(value)).grid(row=row, column=col, padx=5, pady=5)

# Clear button
tk.Button(root, text="CLEAR", width=44, height=2, command=clear).grid(row=5, column=0, columnspan=4, pady=10)

root.mainloop()
