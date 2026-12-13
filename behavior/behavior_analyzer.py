
from database.connection import SessionLocal
from database.models import IntentPlan, ActionHistory


def check_behavior(
    agent_id: int,
    intent_id: int,
    action: str,
    filename: str
) -> dict:
    """
    Check whether the proposed action follows
    the expected sequence in the trusted intent plan.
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
                "reason": "Intent plan not found."
            }

        # Step 3: Read planned actions
        planned_actions = intent.planned_actions

        if not isinstance(planned_actions, dict):
            return {
                "decision": "BLOCK",
                "reason": "Invalid intent plan."
            }

        actions = planned_actions.get("actions")

        if not isinstance(actions, list) or not actions:
            return {
                "decision": "BLOCK",
                "reason": "No planned actions found."
            }

        # Step 4: Fetch successfully executed actions
        history = (
            db.query(ActionHistory)
            .filter_by(
                agent_id=agent_id,
                intent_id=intent_id,
                status="ALLOW"
            )
            .order_by(ActionHistory.id.asc())
            .all()
        )

        # Step 5: Verify previous action sequence
        if len(history) >= len(actions):
            return {
                "decision": "BLOCK",
                "reason": "All planned actions are already completed."
            }

        for index, previous in enumerate(history):

            planned = actions[index]

            if not isinstance(planned, dict):
                return {
                    "decision": "BLOCK",
                    "reason": "Invalid planned action."
                }

            if (
                previous.action != planned.get("action")
                or previous.filename != planned.get("file")
            ):
                return {
                    "decision": "BLOCK",
                    "reason": "Previous action history does not match the trusted plan."
                }

        # Step 6: Check the next expected action
        expected = actions[len(history)]

        if not isinstance(expected, dict):
            return {
                "decision": "BLOCK",
                "reason": "Invalid expected action."
            }

        if (
            expected.get("action") == action
            and expected.get("file") == filename
        ):
            return {
                "decision": "ALLOW",
                "reason": "Action follows the expected behaviour sequence."
            }

        return {
            "decision": "BLOCK",
            "reason": "Unexpected action or invalid action sequence."
        }

    except Exception:
        return {
            "decision": "BLOCK",
            "reason": "Behaviour verification failed."
        }

    finally:
        db.close()


def record_action(
    agent_id: int,
    intent_id: int,
    action: str,
    filename: str
) -> None:
    """
    Record an action only after it has been
    successfully executed.
    """

    db = SessionLocal()

    try:
        history_entry = ActionHistory(
            agent_id=agent_id,
            intent_id=intent_id,
            action=action,
            filename=filename,
            status="ALLOW"
        )

        db.add(history_entry)
        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
