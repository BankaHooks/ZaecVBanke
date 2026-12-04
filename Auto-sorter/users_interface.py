import tkinter as tk
from tkinter import filedialog

def open_folder():
    file_path = filedialog.askdirectory()
    if file_path:
        print("File selected: ", file_path)

root = tk.Tk()
root.geometry('500x200')

x = tk.Button(root , text='Select a file to start', command=open_folder)
x.pack(pady=45)

root.mainloop()

