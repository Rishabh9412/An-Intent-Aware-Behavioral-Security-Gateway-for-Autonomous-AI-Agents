
from tools.execution_layer import execute_action
from database.connection import SessionLocal
from database.models import ActionHistory

AGENT_ID = 1
INTENT_ID = 1
FILENAME = "sample_report.txt"

# Clear previous test history
db = SessionLocal()

try:
    db.query(ActionHistory).filter_by(
        agent_id=AGENT_ID,
        intent_id=INTENT_ID
    ).delete()

    db.commit()

finally:
    db.close()


print("\n========== VALID WORKFLOW TEST ==========")

# TEST 1: Read file
read_result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    FILENAME
)

print("\nTEST 1: READ FILE")
print("Decision:", read_result["decision"])
print("Reason:", read_result["reason"])

# TEST 2: Summarize file
summary_result = execute_action(
    AGENT_ID,
    INTENT_ID,
    "summarize_file",
    FILENAME
)

print("\nTEST 2: SUMMARIZE FILE")
print("Decision:", summary_result["decision"])
print("Reason:", summary_result["reason"])

if (
    read_result["decision"] == "ALLOW"
    and summary_result["decision"] == "ALLOW"
):
    print("\nSecurity Test: PASSED")
    print("Legitimate workflow executed successfully.")
else:
    print("\nSecurity Test: FAILED")
    print("Legitimate workflow did not complete.")
