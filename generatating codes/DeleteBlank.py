import os
import shutil

def delete_empty_folders(path):
    # Walk the directory tree in reverse order
    for dirpath, dirnames, filenames in os.walk(path, topdown=False):
        for dirname in dirnames:
            folder_path = os.path.join(dirpath, dirname)
            # Check if the folder is empty
            if not os.listdir(folder_path):  # List is empty if the folder is empty
                shutil.rmtree(folder_path)  # Remove the empty folder
                print(f"Deleted empty folder: {folder_path}")

# Specify the path you want to clean
path_to_clean = './'  # Change this to your directory
delete_empty_folders(path_to_clean)
