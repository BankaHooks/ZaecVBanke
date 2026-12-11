import tkinter as tk
from tkinter import filedialog
import SortFunc.py as sort


def choose_file() -> str:
    file_path = filedialog.askopenfilename()
    return file_path

def folder_to_sort() -> list:
    list_of_folders = []
    for i in range(3):
        folder = filedialog.askdirectory()
        list_of_folders.append(folder)
    return list_of_folders

root = tk.Tk()
root.geometry('450x300')

tk.Frame(root, pady=25)

exit_button = tk.Button(root , text="Quit" , command=root.destroy, font=("Arial" , 18))
exit_button.pack()

selection_button = tk.Button(root , text='Select a file to start', command=choose_file , font=("Arial" , 18))
selection_button.pack(pady=45)


root.mainloop()

