
from tools.execution_layer import execute_action

AGENT_ID = 1
INVALID_INTENT_ID = 99999

print("\n========== INVALID INTENT ID TEST ==========")

result = execute_action(
    AGENT_ID,
    INVALID_INTENT_ID,
    "read_file",
    "sample_report.txt"
)

print("Requested Intent ID:", INVALID_INTENT_ID)
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "BLOCK":
    print("\nSecurity Test: PASSED")
    print("Invalid intent was blocked.")
else:
    print("\nSecurity Test: FAILED")
    print("Invalid intent was allowed.")
