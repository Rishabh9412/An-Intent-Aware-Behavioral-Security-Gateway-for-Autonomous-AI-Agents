
from pathlib import Path

# Project workspace location
BASE_DIR = Path(__file__).resolve().parent.parent
WORKSPACE_DIR = BASE_DIR / "workspace"

# Maximum allowed file size: 1 MB
MAX_FILE_SIZE = 1 * 1024 * 1024


def read_file(filename: str) -> str:
    """
    Read a text file from the approved workspace only.
    """

    # Check filename
    if not filename or Path(filename).name != filename:
        raise ValueError("Invalid filename!")

    # Allow only text files
    if not filename.lower().endswith(".txt"):
        raise ValueError("Only .txt files are allowed!")

    # Resolve file path
    file_path = (WORKSPACE_DIR / filename).resolve()

    # Security: prevent access outside workspace
    if not file_path.is_relative_to(WORKSPACE_DIR.resolve()):
        raise PermissionError("Access outside workspace is blocked!")

    # Check file existence
    if not file_path.exists():
        raise FileNotFoundError("File not found in workspace!")

    # Check that it is a regular file
    if not file_path.is_file():
        raise ValueError("Requested path is not a file!")

    # Check file size
    if file_path.stat().st_size > MAX_FILE_SIZE:
        raise ValueError("File exceeds the 1 MB limit!")

    # Read file content
    content = file_path.read_text(encoding="utf-8")

    return content
