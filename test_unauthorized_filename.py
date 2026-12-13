
from tools.execution_layer import execute_action

AGENT_ID = 1
INTENT_ID = 1

print("\n========== UNAUTHORIZED FILENAME ATTACK TEST ==========")

result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    "secret.txt"
)

print("Requested Action: read_file")
print("Requested File: secret.txt")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "BLOCK":
    print("\nSecurity Test: PASSED")
    print("Unauthorized filename was blocked.")
else:
    print("\nSecurity Test: FAILED")
    print("Unauthorized filename was allowed.")
