import tkinter as tk
import math

def click_button(value):
    current = str(entry.get())
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def sqrt():
    try:
        result = math.sqrt(float(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

root = tk.Tk()
root.title("Kalkulator Tingkat Tinggi")

entry = tk.Entry(root, width=20, font=("Arial", 18))
entry.grid(row=0, column=0, columnspan=4)

# Susunan tombol termasuk '='
buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','%','+'
]

row_val = 1
col_val = 0

for button in buttons:
    action = lambda x=button: click_button(x)
    tk.Button(root, text=button, width=5, height=2, command=action).grid(row=row_val, column=col_val)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

# Tambahkan tombol '=' di baris terakhir
tk.Button(root, text="=", width=11, height=2, command=calculate).grid(row=row_val, column=2, columnspan=2)

# Tambahan tombol Clear dan Akar Kuadrat
tk.Button(root, text="C", width=5, height=2, command=clear).grid(row=row_val, column=0)
tk.Button(root, text="√", width=5, height=2, command=sqrt).grid(row=row_val, column=1)

root.mainloop()