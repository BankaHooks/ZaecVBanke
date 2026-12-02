import shutil
import os
import pathlib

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
    if cur_path in categories:
        return categories[cur_path]
    else:
        return "Other"

for file_path in download_folder.iterdir():
    if file_path.is_file():
        files_list.append(file_path)

