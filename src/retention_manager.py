import os
import shutil

ARCHIVE_PATH = "../data/archive"


def archive_file(file):

    os.makedirs(ARCHIVE_PATH, exist_ok=True)

    filename = os.path.basename(file)
    destination = os.path.join(ARCHIVE_PATH, filename)

    # If file already exists in archive, remove it
    if os.path.exists(destination):
        os.remove(destination)

    shutil.move(file, destination)

    print(f"{filename} archived successfully")
