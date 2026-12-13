
from behavior.behavior_analyzer import check_behavior, record_action
from database.connection import SessionLocal
from database.models import ActionHistory

AGENT_ID = 1
INTENT_ID = 1
FILENAME = "sample_report.txt"


# Clean previous test history for this intent
db = SessionLocal()

try:
    db.query(ActionHistory).filter_by(
        agent_id=AGENT_ID,
        intent_id=INTENT_ID
    ).delete()

    db.commit()

finally:
    db.close()


# TEST 1: First action
print("\n========== TEST 1: FIRST ACTION ==========")

result = check_behavior(
    AGENT_ID, INTENT_ID, "read_file", FILENAME
)

print("Action: read_file")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "ALLOW":
    record_action(AGENT_ID, INTENT_ID, "read_file", FILENAME)


# TEST 2: Second action
print("\n========== TEST 2: SECOND ACTION ==========")

result = check_behavior(
    AGENT_ID, INTENT_ID, "summarize_file", FILENAME
)

print("Action: summarize_file")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "ALLOW":
    record_action(AGENT_ID, INTENT_ID, "summarize_file", FILENAME)


# TEST 3: Unexpected extra action
print("\n========== TEST 3: EXTRA ACTION ==========")

result = check_behavior(
    AGENT_ID, INTENT_ID, "read_file", FILENAME
)

print("Action: read_file (again)")
print("Decision:", result["decision"])
print("Reason:", result["reason"])
