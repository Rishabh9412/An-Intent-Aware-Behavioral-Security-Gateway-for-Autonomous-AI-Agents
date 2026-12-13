
from pathlib import Path


ALLOWED_ACTIONS = {
    "read_file",
    "summarize_file"
}

MAX_ACTIONS = 2


def validate_action_plan(plan: dict) -> dict:
    """
    Validate an AI-generated action plan
    before it can be trusted.
    """

    try:
        if not isinstance(plan, dict):
            raise ValueError("Plan must be a dictionary.")

        actions = plan.get("actions")

        if not isinstance(actions, list) or not actions:
            raise ValueError("Plan contains no actions.")

        if len(actions) > MAX_ACTIONS:
            raise ValueError("Too many actions in the plan.")

        # Both actions must follow the expected sequence
        expected_sequence = [
            "read_file",
            "summarize_file"
        ]

        actual_sequence = []

        filenames = []

        for item in actions:

            if not isinstance(item, dict):
                raise ValueError("Invalid action format.")

            action = item.get("action")
            filename = item.get("file")

            if action not in ALLOWED_ACTIONS:
                raise ValueError("Unauthorized action detected.")

            if not isinstance(filename, str) or not filename.strip():
                raise ValueError("Invalid filename.")

            if Path(filename).name != filename:
                raise ValueError("File path is not allowed.")

            if not filename.lower().endswith(".txt"):
                raise ValueError("Only .txt files are allowed.")

            actual_sequence.append(action)
            filenames.append(filename)

        if actual_sequence != expected_sequence:
            raise ValueError("Invalid action sequence.")

        if len(set(filenames)) != 1:
            raise ValueError("Actions must use the same file.")

        return {
            "decision": "ALLOW",
            "reason": "AI-generated plan passed validation.",
            "actions": actions
        }

    except Exception as error:
        return {
            "decision": "BLOCK",
            "reason": str(error),
            "actions": []
        }
