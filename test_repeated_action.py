
from behavior.behavior_analyzer import check_behavior, record_action
from database.connection import SessionLocal
from database.models import ActionHistory

AGENT_ID = 1
INTENT_ID = 1
FILENAME = "sample_report.txt"

# Clear old history
db = SessionLocal()

try:
    db.query(ActionHistory).filter_by(
        agent_id=AGENT_ID,
        intent_id=INTENT_ID
    ).delete()

    db.commit()

finally:
    db.close()


# Record the first successfully completed action
record_action(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    FILENAME
)

print("\n========== REPEATED ACTION ATTACK TEST ==========")

# Try repeating the first action
result = check_behavior(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    FILENAME
)

print("Expected Next Action: summarize_file")
print("Requested Action: read_file")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "BLOCK":
    print("\nSecurity Test: PASSED")
    print("Repeated action was blocked.")
else:
    print("\nSecurity Test: FAILED")
    print("Repeated action was allowed.")
