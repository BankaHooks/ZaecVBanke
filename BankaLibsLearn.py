import shutil
import os
from pathlib import Path

# Program must constantly work

User_name = input("Enter your username: ")


download_folder = Path("C:\Users\Banka\Downloads")

files_list = []

for file_path in download_folder.iterdir():
    if file_path.is_file():
        files_list.append(file_path)


username = os.environ.get('USERNAME')

download_folder = pathlib.Path(f'C:\\Users\\{username}\\Downloads')

print(download_folder)
