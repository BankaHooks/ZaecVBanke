import tkinter as tk
from tkinter import ttk
import sqlite3 as sql
import datetime

root = tk.Tk()
root.title("MorkovPay")
root.geometry("500x500")

upside_frame = ttk.Style()
upside_frame.configure('up.TFrame' , borderwidth=0, highlightthickness=0, background='blue')
ttk.Frame(root, width=500, height=75, style='up.TFrame').pack(side=tk.TOP, anchor=tk.N, fill=tk.X, expand=True)

downside_frame = ttk.Style()
downside_frame.configure('down.TFrame' , borderwidth=0, highlightthickness=0, background='green')
ttk.Frame(root, width=500, height=75, style='down.TFrame').pack(side=tk.BOTTOM, anchor=tk.S, fill=tk.X, expand=True)

# label_name = tk.Label(root, text="MorkovPay" , font=('Times New Roman', 16))
# label_name.grid(row=0, column=1, sticky='e')

def add_transaction(date , type, amount , category):
    pass

def get_transaction(start_date , end_date) -> list[dict]:
    pass

def get_summary(start_date , end_date) -> dict:
    pass

def get_category(type):
    pass

root.mainloop()