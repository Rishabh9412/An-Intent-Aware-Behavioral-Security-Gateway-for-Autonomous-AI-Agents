
from agent.intent_manager import register_trusted_intent
from agent.plan_validator import validate_action_plan


AGENT_ID = 1

user_request = "Summarize sample_report.txt"

plan = {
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

# Step 1: Validate the plan
validation_result = validate_action_plan(plan)

print("\n========== INTENT MANAGER TEST ==========")

print("\nPlan Validation:", validation_result["decision"])

# Step 2: Register trusted intent
result = register_trusted_intent(
    AGENT_ID,
    user_request,
    validation_result
)

print("\nIntent Registration:", result["decision"])
print("Reason:", result["reason"])
print("Generated Intent ID:", result["intent_id"])

if result["decision"] == "ALLOW":
    print("\nIntent Manager Test: PASSED")
else:
    print("\nIntent Manager Test: FAILED")
