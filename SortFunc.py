import shutil
import os
import pathlib
import time

categories = {
    "Images" : (".bmp" , ".dib" , ".rle" , ".gif", ".tiff" , ".tif" , ".jpeg" , ".jfif" , ".jpg" , ".JPG" , ".jpe", ".png", ".webp", ".avif", ".heif", ".heic", ".raw", ".psd", ".svg", ".eps", ".ai", ".cdr"),
    "Documents" : (".txt" , ".doc" , ".docx" , ".odt" , ".rtf" , ".xlsx" , ".ods" , ".pptx" , ".odp", ".pdf", ".xml" , ".log"),
    "Archives" : (".zip" , ".rar" , ".exe" , ".com" , ".bat" , ".tar"),
}

try:
    username = os.environ.get('USERNAME') # Getting username
    download_folder = pathlib.Path(f'C:\\Users\\{username}\\Downloads') # Getting path of download folder
except OSError:
    print("Error of finding Downloads folder")


def categorize(file_path: pathlib.Path) -> str:
    cur_path = file_path.suffix.lower()
    for category, extensions in categories.items():
        if cur_path in extensions:
            return category
    return "Other"

try:
    desktop = os.path.join(os.path.expanduser('~'), 'Desktop') #path to desktop
    images_folder : str = os.path.join(desktop, 'images') #path to folder Images
    documents_folder : str = os.path.join(desktop, 'documents') #path to folder Documents
    archives_folder : str = os.path.join(desktop, 'archives') #path to folder Archives
    os.makedirs(images_folder, exist_ok=True) #making Images folder
    os.makedirs(documents_folder, exist_ok=True) #making Documents folder
    os.makedirs(archives_folder, exist_ok=True) #making Archives folder
except OSError:
    print("Error of creating folders")

starting_file_sorting = input('Insert path of the starting file (C:\\Users\\{username}\\Downloads\\{file_name.format}): ')

try:
    while True:
        files_list_time_sorting = [file_path for file_path in download_folder.iterdir() if file_path.is_file() and os.path.getctime(file_path) >= os.path.getctime(starting_file_sorting)]  # make list of sorted files by time
        for file in files_list_time_sorting: #Iteration sorting files and checking theire type
            if categorize(file) == 'Images' and images_folder != None: # - Check if images_folder created
                shutil.move(file, images_folder)
            elif categorize(file) == 'Documents' and documents_folder != None: 
                shutil.move(file, documents_folder)
            elif categorize(file) == 'Archives' and archives_folder != None:
                shutil.move(file, archives_folder)
            else:
                print("Error of categorizing file")
        time.sleep(0.35)
except KeyboardInterrupt:
    print("\nCancelling...")
