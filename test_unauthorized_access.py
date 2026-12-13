
from tools.execution_layer import execute_action

AGENT_ID = 1
INTENT_ID = 1

print("\n========== UNAUTHORIZED FILE ACCESS TEST ==========")

result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    "secret.txt"
)

print("Requested File: secret.txt")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["result"] is None:
    print("Security Test: PASSED")
    print("Unauthorized file was not accessed.")
else:
    print("Security Test: FAILED")
    print("Unexpected file content returned.")
