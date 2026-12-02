import shutil
import os
from pathlib import Path

# Program must constantly work

username = os.environ.get('USERNAME')

download_folder = pathlib.Path(f'C:\\Users\\{username}\\Downloads')

files_list = []

for file_path in download_folder.iterdir():
    if file_path.is_file():
        files_list.append(file_path)

#I Love You
