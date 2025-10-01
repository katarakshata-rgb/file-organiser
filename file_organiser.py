import os
import shutil

# Path to organize (Downloads folder dynamically)
path = os.path.expanduser("~/Downloads")

# Loop through all items in the folder
for item in os.listdir(path):
    full_path = os.path.join(path, item)
    
    if os.path.isfile(full_path):
        # Get the file extension without the dot, in lowercase
        ext = os.path.splitext(item)[1][1:].lower()
        if not ext:  # Skip files with no extension
            ext = "others"
        
        # Create folder if it doesn't exist
        folder_path = os.path.join(path, ext)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        
        # Move the file
        try:
            shutil.move(full_path, folder_path)
            print(f"Moved {item} -> {ext}")
        except Exception as e:
            print(f"Error moving {item}: {e}")
