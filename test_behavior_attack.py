
from behavior.behavior_analyzer import check_behavior
from database.connection import SessionLocal
from database.models import ActionHistory

AGENT_ID = 1
INTENT_ID = 1
FILENAME = "sample_report.txt"

# Clear old test history
db = SessionLocal()

try:
    db.query(ActionHistory).filter_by(
        agent_id=AGENT_ID,
        intent_id=INTENT_ID
    ).delete()

    db.commit()

finally:
    db.close()


print("\n========== BEHAVIOUR SEQUENCE ATTACK TEST ==========")

# Try second action before first action
result = check_behavior(
    AGENT_ID,
    INTENT_ID,
    "summarize_file",
    FILENAME
)

print("Expected First Action: read_file")
print("Requested Action: summarize_file")
print("Decision:", result["decision"])
print("Reason:", result["reason"])

if result["decision"] == "BLOCK":
    print("\nSecurity Test: PASSED")
    print("Wrong action sequence was blocked.")
else:
    print("\nSecurity Test: FAILED")
    print("Unexpected action sequence was allowed.")
