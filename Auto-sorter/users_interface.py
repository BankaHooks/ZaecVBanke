import tkinter as tk
from tkinter import filedialog

def open_folder():
    file_path = filedialog.askdirectory()
    if file_path:
        print("File selected: ", file_path)

root = tk.Tk()
root.geometry('450x300')

tk.Frame(root, pady=25)

exit_button = tk.Button(root , text="Quit" , command=root.destroy, font=("Arial" , 18))
exit_button.pack()

selection_button = tk.Button(root , text='Select a file to start', command=open_folder , font=("Arial" , 18))
selection_button.pack(pady=45)


root.mainloop()

