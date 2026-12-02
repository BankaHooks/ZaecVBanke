import shutil
import os
import pathlib

# Program must constantly work

username = os.environ.get('USERNAME') # Getting username

download_folder = pathlib.Path(f'C:\\Users\\{username}\\Downloads') # Getting path of download folder

files_list = [] # List of files to sort

for file_path in download_folder.iterdir():
    if file_path.is_file():
        files_list.append(file_path)

#I Love You
