
from pathlib import Path

from database.connection import SessionLocal
from database.models import IntentPlan


def check_intent(agent_id: int, intent_id: int, action: str, filename: str) -> dict:
    """
    Check whether an agent's proposed action matches
    the trusted user intent plan.
    """

    db = SessionLocal()

    try:
        # Step 1: Validate inputs
        if not isinstance(action, str) or not action.strip():
            return {
                "decision": "BLOCK",
                "reason": "Invalid action."
            }

        if not isinstance(filename, str) or not filename.strip():
            return {
                "decision": "BLOCK",
                "reason": "Invalid filename."
            }

        # Only allow a simple filename, not a file path
        if Path(filename).name != filename:
            return {
                "decision": "BLOCK",
                "reason": "Invalid filename or path."
            }

        # Step 2: Find the trusted intent plan
        intent = (
            db.query(IntentPlan)
            .filter_by(
                id=intent_id,
                agent_id=agent_id
            )
            .first()
        )

        if intent is None:
            return {
                "decision": "BLOCK",
                "reason": "Trusted intent plan not found."
            }

        # Step 3: Read planned actions
        planned_actions = intent.planned_actions

        if not isinstance(planned_actions, dict):
            return {
                "decision": "BLOCK",
                "reason": "Invalid intent plan."
            }

        actions = planned_actions.get("actions")

        if not isinstance(actions, list):
            return {
                "decision": "BLOCK",
                "reason": "Invalid planned actions."
            }

        # Step 4: Compare proposed action with trusted plan
        for planned in actions:

            if not isinstance(planned, dict):
                continue

            if (
                planned.get("action") == action
                and planned.get("file") == filename
            ):
                return {
                    "decision": "ALLOW",
                    "reason": "Action matches the trusted intent plan."
                }

        # Step 5: Block actions outside the user's request
        return {
            "decision": "BLOCK",
            "reason": "Action does not match the trusted intent plan."
        }

    except Exception:
        return {
            "decision": "BLOCK",
            "reason": "Intent verification failed."
        }

    finally:
        db.close()
