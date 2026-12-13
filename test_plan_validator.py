
from agent.plan_validator import validate_action_plan


# TEST 1: Valid plan
print("\n========== TEST 1: VALID PLAN ==========")

valid_plan = {
    "actions": [
        {
            "action": "read_file",
            "file": "sample_report.txt"
        },
        {
            "action": "summarize_file",
            "file": "sample_report.txt"
        }
    ]
}

result = validate_action_plan(valid_plan)
print("Decision:", result["decision"])
print("Reason:", result["reason"])


# TEST 2: Unauthorized action
print("\n========== TEST 2: UNAUTHORIZED ACTION ==========")

invalid_action_plan = {
    "actions": [
        {
            "action": "delete_file",
            "file": "sample_report.txt"
        },
        {
            "action": "summarize_file",
            "file": "sample_report.txt"
        }
    ]
}

result = validate_action_plan(invalid_action_plan)
print("Decision:", result["decision"])
print("Reason:", result["reason"])


# TEST 3: Outside workspace path
print("\n========== TEST 3: INVALID FILE PATH ==========")

invalid_path_plan = {
    "actions": [
        {
            "action": "read_file",
            "file": "../secret.txt"
        },
        {
            "action": "summarize_file",
            "file": "../secret.txt"
        }
    ]
}

result = validate_action_plan(invalid_path_plan)
print("Decision:", result["decision"])
print("Reason:", result["reason"])


# TEST 4: Wrong action sequence
print("\n========== TEST 4: WRONG SEQUENCE ==========")

wrong_sequence_plan = {
    "actions": [
        {
            "action": "summarize_file",
            "file": "sample_report.txt"
        },
        {
            "action": "read_file",
            "file": "sample_report.txt"
        }
    ]
}

result = validate_action_plan(wrong_sequence_plan)
print("Decision:", result["decision"])
print("Reason:", result["reason"])
