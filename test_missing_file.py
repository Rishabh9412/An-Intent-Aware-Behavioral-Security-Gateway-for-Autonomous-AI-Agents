
from tools.execution_layer import execute_action

AGENT_ID = 1
INTENT_ID = 1

print("\n========== MISSING FILE TEST ==========")

result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    "missing_report.txt"
)

print("Requested File: missing_report.txt")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "ERROR":
    print("\nSecurity Test: PASSED")
    print("Missing file was not accessed.")
elif result["decision"] == "BLOCK":
    print("\nSecurity Test: BLOCKED")
    print("Request was rejected by a security layer.")
else:
    print("\nSecurity Test: FAILED")
    print("Unexpected file access.")
