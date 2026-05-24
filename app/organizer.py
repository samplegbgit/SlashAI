import os
import shutil

def organize_files(path):
    files = os.listdir(path)

    for file in files:
        full_path = os.path.join(path, file)

        if os.path.isfile(full_path):
            ext = file.split(".")[-1]

            folder = os.path.join(path, ext.upper())

            if not os.path.exists(folder):
                os.mkdir(folder)

            shutil.move(full_path, os.path.join(folder, file))

    print("Files organized successfully!")