
from tools.file_tools import read_file

print("\n========== WORKSPACE SECURITY TEST ==========")

try:
    print("Trying to access a file outside workspace...")

    content = read_file("../secret.txt")

    print("Security Test: FAILED")
    print("Unexpected access:", content)

except (PermissionError, ValueError) as error:
    print("\nSecurity Test: PASSED")
    print("Unauthorized access blocked.")
    print("Reason:", error)

except Exception as error:
    print("\nUnexpected error:")
    print(type(error).__name__, error)
