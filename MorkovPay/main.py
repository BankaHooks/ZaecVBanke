import tkinter as tk
from tkinter import ttk
import sqlite3 as sql
import datetime

root = tk.Tk()
root.title("MorkovPay")
root.geometry("500x500")

frame = ttk.Style()
frame.configure('Danger.TFrame', background='white' , borderwidth=2,
            relief='raised')
ttk.Frame(root, width=200, height=200, style='Danger.TFrame').pack(padx=10, pady=10)

label_name = tk.Label(frame, text="MorkovPay")
label_name.grid(row=0, column=0, sticky='e')

def add_transaction(date , type, amount , category):
    pass

def get_transaction(start_date , end_date) -> list[dict]:
    pass

def get_summary(start_date , end_date) -> dict:
    pass

def get_category(type):
    pass

root.mainloop()