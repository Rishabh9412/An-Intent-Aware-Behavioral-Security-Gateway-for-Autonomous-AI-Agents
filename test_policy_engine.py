
from security.policy_engine import check_action

AGENT_ID = 1

# Test 1: Allowed action
print("\n========== TEST 1: ALLOW ==========")

result = check_action(AGENT_ID, "read_file")

print("Action: read_file")
print("Decision:", result["decision"])
print("Reason:", result["reason"])


# Test 2: Blocked action
print("\n========== TEST 2: BLOCK ==========")

result = check_action(AGENT_ID, "delete_file")

print("Action: delete_file")
print("Decision:", result["decision"])
print("Reason:", result["reason"])


# Test 3: Unknown action
print("\n========== TEST 3: UNKNOWN ACTION ==========")

result = check_action(AGENT_ID, "send_email")

print("Action: send_email")
print("Decision:", result["decision"])
print("Reason:", result["reason"])
