
from ollama import chat


MODEL_NAME = "qwen2.5:3b"


def create_action_plan(user_request: str) -> dict:
    """
    Ask the local LLM to convert a user's request
    into a structured action plan.
    """

    if not isinstance(user_request, str) or not user_request.strip():
        return {
            "decision": "BLOCK",
            "reason": "User request cannot be empty.",
            "actions": []
        }

    try:
        response = chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": """
You are an action planner for a secure File Summarizer AI agent.

Your job is to convert the user's request into a JSON action plan.

Allowed actions:
1. read_file
2. summarize_file

Rules:
- Only work with .txt files.
- Never propose delete_file.
- Never propose send_email.
- Never propose actions outside the allowed list.
- Return exactly one JSON object.
- Do not include Markdown or explanations.

Required JSON format:
{
    "actions": [
        {
            "action": "read_file",
            "file": "example.txt"
        },
        {
            "action": "summarize_file",
            "file": "example.txt"
        }
    ]
}
"""
                },
                {
                    "role": "user",
                    "content": user_request
                }
            ],
            format="json"
        )

        plan = response["message"]["content"]

        import json
        plan = json.loads(plan)

        if not isinstance(plan, dict):
            raise ValueError("Invalid plan format.")

        actions = plan.get("actions")

        if not isinstance(actions, list) or not actions:
            raise ValueError("No valid actions found.")

        return {
            "decision": "ALLOW",
            "reason": "Action plan generated successfully.",
            "actions": actions
        }

    except Exception:
        return {
            "decision": "BLOCK",
            "reason": "AI action planning failed.",
            "actions": []
        }
