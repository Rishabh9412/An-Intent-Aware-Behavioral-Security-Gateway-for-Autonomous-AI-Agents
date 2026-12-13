
from tools.execution_layer import execute_action

AGENT_ID = 1
INTENT_ID = 1
FILENAME = "sample_report.txt"


print("\n========== TEST 1: READ FILE ==========")

result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    FILENAME
)

print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["result"]:
    print("File Content:")
    print(result["result"])


print("\n========== TEST 2: SUMMARIZE FILE ==========")

result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "summarize_file",
    FILENAME
)

print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["result"]:
    print("Summary:")
    print(result["result"])
