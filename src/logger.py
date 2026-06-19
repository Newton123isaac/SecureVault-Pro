from datetime import datetime
import os

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(
    LOG_FOLDER,
    "activity.log"
)


def setup_logs():

    os.makedirs(LOG_FOLDER, exist_ok=True)


def write_log(message):

    setup_logs()

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(LOG_FILE, "a") as file:

        file.write(
            f"[{timestamp}] {message}\n"
        )