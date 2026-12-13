
from agent.agent import create_action_plan


print("\n========== AI AGENT PLANNER TEST ==========")

user_request = "Summarize sample_report.txt"

result = create_action_plan(user_request)

print("\nUser Request:")
print(user_request)

print("\nPlanner Decision:")
print(result["decision"])

print("\nPlanner Reason:")
print(result["reason"])

print("\nGenerated Action Plan:")

for action in result["actions"]:
    print(action)


if (
    result["decision"] == "ALLOW"
    and len(result["actions"]) == 2
):
    print("\nPlanner Test: PASSED")
else:
    print("\nPlanner Test: FAILED")
