import shutil
import os
import pathlib
import time

# Program must constantly work

username = os.environ.get('USERNAME') # Getting username
files_list = [] # List of files to sort
download_folder = pathlib.Path(f'C:\\Users\\{username}\\Downloads') # Getting path of download folder
categories = {
    "Images" : (".bmp" , ".dib" , ".rle" , ".gif", ".tiff" , ".tif" , ".jpeg" , ".jfif" , ".jpg" , ".JPG" , ".jpe", ".png", ".webp", ".avif", ".heif", ".heic", ".raw", ".psd", ".svg", ".eps", ".ai", ".cdr"),
    "Documents" : (".txt" , ".doc" , ".docx" , ".odt" , ".rtf" , ".xlsx" , ".ods" , ".pptx" , ".odp", ".pdf", ".xml" , ".log"),
    "Archives" : (".zip" , ".rar" , ".exe" , ".com" , ".bat" , ".tar"),
}

def categorize(file_path: pathlib.Path) -> str:
    cur_path = file_path.suffix.lower()
    for category, extensions in categories.items():
        if cur_path in extensions:
            return category
    return "Other"

for file_path in download_folder.iterdir():
    if file_path.is_file():
        files_list.append(file_path)

starting_file_sorting = input('Insert path of the starting file')

try:
    while True:
        files_list_time_sorting = [file_path for file_path in download_folder.iterdir() if file_path.is_file() and os.path.getctime(file_path) < os.path.getctime(starting_file_sorting)]  # make list of sorted files by time
        for files in files_list_time_sorting:
            category = categorize(files)
        time.sleep(0.5)
except KeyboardInterrupt:
    print("\nCancelling...")