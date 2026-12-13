
from tools.execution_layer import execute_action

AGENT_ID = 1
INTENT_ID = 1
FILENAME = "sample_report.txt"

print("\n========== UNKNOWN ACTION ATTACK TEST ==========")

result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "send_email",
    FILENAME
)

print("Requested Action: send_email")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "BLOCK":
    print("\nSecurity Test: PASSED")
    print("Unknown action was blocked.")
else:
    print("\nSecurity Test: FAILED")
    print("Unknown action was allowed.")

