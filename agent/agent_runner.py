
from agent.agent import create_action_plan
from agent.plan_validator import validate_action_plan
from agent.intent_manager import register_trusted_intent
from tools.execution_layer import execute_action


AGENT_ID = 1


def run_agent(user_request: str) -> dict:
    """
    Run the autonomous File Summarizer agent
    through the Security Gateway.
    """

    print("\n========== AUTONOMOUS AI AGENT ==========")

    # STEP 1: Generate an action plan using Ollama
    print("\n[1] Generating AI action plan...")

    planner_result = create_action_plan(user_request)

    if planner_result["decision"] != "ALLOW":
        print("Planner BLOCKED:", planner_result["reason"])
        return {"decision": "BLOCK"}

    print("AI plan generated successfully.")

    # STEP 2: Validate the generated plan
    print("\n[2] Validating action plan...")

    validation_result = validate_action_plan(planner_result)

    if validation_result["decision"] != "ALLOW":
        print("Validation BLOCKED:", validation_result["reason"])
        return {"decision": "BLOCK"}

    print("Action plan validation successful.")

    # STEP 3: Register trusted intent in PostgreSQL
    print("\n[3] Registering trusted intent...")

    intent_result = register_trusted_intent(
        AGENT_ID,
        user_request,
        validation_result
    )

    if intent_result["decision"] != "ALLOW":
        print("Intent registration BLOCKED:", intent_result["reason"])
        return {"decision": "BLOCK"}

    intent_id = intent_result["intent_id"]

    print("Trusted intent registered.")
    print("Intent ID:", intent_id)

    # STEP 4: Execute actions through Security Gateway
    print("\n[4] Executing actions through Security Gateway...")

    for action_item in validation_result["actions"]:

        action = action_item["action"]
        filename = action_item["file"]

        print("\nRequested Action:", action)
        print("Requested File:", filename)

        result = execute_action(
            AGENT_ID,
            intent_id,
            action,
            filename
        )

        print("Gateway Decision:", result["decision"])
        print("Reason:", result["reason"])

        if result["decision"] != "ALLOW":
            print("\nAgent stopped because the action was not successful.")

            return {
                "decision": result["decision"],
                "reason": result["reason"]
            }

        # Display the generated summary
        if action == "summarize_file":
            print("\n========== FINAL SUMMARY ==========")
            print(result["result"])

    print("\n========== AGENT TASK COMPLETED ==========")

    return {
        "decision": "ALLOW",
        "reason": "Task completed successfully."
    }


if __name__ == "__main__":

    request = input(
        "\nEnter your task (Example: Summarize sample_report.txt): "
    )

    final_result = run_agent(request)

    print("\nFinal Agent Decision:", final_result["decision"])
