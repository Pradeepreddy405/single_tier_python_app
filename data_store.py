import os

DATA_FILE = "data/records.txt"

def init_storage():
    """Ensure data directory and file exist."""
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(DATA_FILE):
        open(DATA_FILE, "w").close()

def save_record(record: str):
    """Append a new record to the text file."""
    with open(DATA_FILE, "a") as f:
        f.write(record + "\n")

def get_all_records():
    """Read all stored records."""
    with open(DATA_FILE, "r") as f:
        return [line.strip() for line in f.readlines()]

