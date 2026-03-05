import os
import shutil

source_folder = "source_images"
destination_folder = "jpg_files"

# destination folder create if not exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# check all files in source folder
for file in os.listdir(source_folder):
    if file.endswith(".jpg"):
        src_path = os.path.join(source_folder, file)
        dest_path = os.path.join(destination_folder, file)

        shutil.move(src_path, dest_path)
        print(file, "moved successfully")

print("All JPG files moved.")