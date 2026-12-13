
from pathlib import Path

# Get the project folder
BASE_DIR = Path(__file__).resolve().parent

# Locate the sample file
file_path = BASE_DIR / "sample_report.txt"

try:
    content = file_path.read_text(encoding="utf-8")

    print("File read successfully!")
    print("\nFile Content:\n")
    print(content)

except Exception as error:
    print("File reading failed!")
    print(error)
