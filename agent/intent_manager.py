
from pathlib import Path

from database.connection import SessionLocal
from database.models import IntentPlan


def register_trusted_intent(
    agent_id: int,
    user_request: str,
    validated_plan: dict
) -> dict:
    """
    Verify the plan against the user's request
    and register it as a trusted intent.
    """

    db = SessionLocal()

    try:
        # Step 1: Validate user request
        if not isinstance(user_request, str) or not user_request.strip():
            raise ValueError("Invalid user request.")

        request_lower = user_request.lower()

        if "summarize" not in request_lower:
            raise ValueError("Only summarization requests are supported.")

        # Step 2: Validate the plan again
        if not isinstance(validated_plan, dict):
            raise ValueError("Invalid validated plan.")

        if validated_plan.get("decision") != "ALLOW":
            raise ValueError("Plan has not passed validation.")

        actions = validated_plan.get("actions")

        if not isinstance(actions, list) or len(actions) != 2:
            raise ValueError("Invalid action plan.")

        filename = actions[0].get("file")

        if not isinstance(filename, str) or not filename.strip():
            raise ValueError("Invalid filename.")

        # Step 3: Check that the requested filename
        # is explicitly present in the user's request
        if filename.lower() not in request_lower:
            raise ValueError(
                "Planned filename does not match user request."
            )

        # Step 4: Confirm that the agent exists
        from database.models import Agent

        agent = db.query(Agent).filter_by(id=agent_id).first()

        if agent is None:
            raise ValueError("Agent not found.")

        # Step 5: Store the trusted intent plan
        intent = IntentPlan(
            agent_id=agent_id,
            user_request=user_request,
            planned_actions={
                "actions": actions
            }
        )

        db.add(intent)
        db.commit()
        db.refresh(intent)

        return {
            "decision": "ALLOW",
            "reason": "Trusted intent registered successfully.",
            "intent_id": intent.id
        }

    except Exception as error:
        db.rollback()

        return {
            "decision": "BLOCK",
            "reason": str(error),
            "intent_id": None
        }

    finally:
        db.close()
