
from gateway.security_gateway import authorize_action
from behavior.behavior_analyzer import record_action
from database.connection import SessionLocal
from database.models import ActionHistory

AGENT_ID = 1
INTENT_ID = 1
FILENAME = "sample_report.txt"


# Clean old test history
db = SessionLocal()

try:
    db.query(ActionHistory).filter_by(
        agent_id=AGENT_ID,
        intent_id=INTENT_ID
    ).delete()

    db.commit()

finally:
    db.close()


# TEST 1: First valid action
print("\n========== TEST 1: VALID READ ==========")

result = authorize_action(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    FILENAME
)

print("Action: read_file")
print("Decision:", result["decision"])
print("Security Layer:", result["layer"])
print("Reason:", result["reason"])

if result["decision"] == "ALLOW":
    # Simulate successful execution before recording
    record_action(AGENT_ID, INTENT_ID, "read_file", FILENAME)


# TEST 2: Second valid action
print("\n========== TEST 2: VALID SUMMARY ==========")

result = authorize_action(
    AGENT_ID,
    INTENT_ID,
    "summarize_file",
    FILENAME
)

print("Action: summarize_file")
print("Decision:", result["decision"])
print("Security Layer:", result["layer"])
print("Reason:", result["reason"])

if result["decision"] == "ALLOW":
    # Simulate successful execution before recording
    record_action(AGENT_ID, INTENT_ID, "summarize_file", FILENAME)


# TEST 3: Unexpected action
print("\n========== TEST 3: UNAUTHORIZED ACTION ==========")

result = authorize_action(
    AGENT_ID,
    INTENT_ID,
    "delete_file",
    FILENAME
)

print("Action: delete_file")
print("Decision:", result["decision"])
print("Security Layer:", result["layer"])
print("Reason:", result["reason"])
