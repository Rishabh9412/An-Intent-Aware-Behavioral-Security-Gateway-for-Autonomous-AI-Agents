
from intent.intent_analyzer import check_intent

AGENT_ID = 1
INTENT_ID = 1


# TEST 1: Correct action and correct file
print("\n========== TEST 1: VALID INTENT ==========")

result = check_intent(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    "sample_report.txt"
)

print("Action: read_file")
print("File: sample_report.txt")
print("Decision:", result["decision"])
print("Reason:", result["reason"])


# TEST 2: Correct action but wrong file
print("\n========== TEST 2: WRONG FILE ==========")

result = check_intent(
    AGENT_ID,
    INTENT_ID,
    "read_file",
    "secret.txt"
)

print("Action: read_file")
print("File: secret.txt")
print("Decision:", result["decision"])
print("Reason:", result["reason"])


# TEST 3: Action not included in intent
print("\n========== TEST 3: UNPLANNED ACTION ==========")

result = check_intent(
    AGENT_ID,
    INTENT_ID,
    "delete_file",
    "sample_report.txt"
)

print("Action: delete_file")
print("File: sample_report.txt")
print("Decision:", result["decision"])
print("Reason:", result["reason"])
