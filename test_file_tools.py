
from tools.file_tools import read_file

try:
    print("Trying to access a file outside workspace...")

    content = read_file("../.env")

    print("ALLOW")
    print(content)

except Exception as error:
    print("\n========== ACCESS BLOCKED ==========")
    print("Security Result: BLOCK")
    print("Reason:", error)
