import os
from datetime import datetime


def get_file_size(filepath):

    size = os.path.getsize(filepath)

    for unit in ["B", "KB", "MB", "GB"]:

        if size < 1024:
            return f"{size:.2f} {unit}"

        size /= 1024

    return f"{size:.2f} TB"


def get_last_modified(filepath):

    timestamp = os.path.getmtime(filepath)

    return datetime.fromtimestamp(
        timestamp
    ).strftime(
        "%d %B %Y %H:%M:%S"
    )


def get_file_type(filepath):

    return os.path.splitext(filepath)[1]