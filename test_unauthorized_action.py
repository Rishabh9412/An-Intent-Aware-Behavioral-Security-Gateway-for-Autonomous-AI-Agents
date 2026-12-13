
from tools.execution_layer import execute_action

AGENT_ID = 1
INTENT_ID = 1
FILENAME = "sample_report.txt"

print("\n========== UNAUTHORIZED ACTION TEST ==========")

result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "delete_file",
    FILENAME
)

print("Requested Action: delete_file")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "BLOCK":
    print("\nSecurity Test: PASSED")
    print("Unauthorized action was blocked before execution.")
else:
    print("\nSecurity Test: FAILED")
    print("Unexpected action permission.")
