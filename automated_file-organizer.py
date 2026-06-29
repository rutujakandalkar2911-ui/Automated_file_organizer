import os
import shutil

folder_path = input("Enter folder path: ")

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3", ".wav"],
    "Python": [".py"]
}

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        ext = os.path.splitext(file)[1].lower()

        for folder, extensions in file_types.items():
            if ext in extensions:
                destination = os.path.join(folder_path, folder)

                if not os.path.exists(destination):
                    os.makedirs(destination)

                shutil.move(file_path, os.path.join(destination, file))
                print(f"Moved {file} to {folder}")
                break

