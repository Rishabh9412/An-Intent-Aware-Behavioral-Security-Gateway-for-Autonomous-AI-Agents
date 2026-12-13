
from database.connection import SessionLocal
from database.models import Agent, Policy


def check_action(agent_id: int, action: str) -> dict:
    """
    Check whether an agent is allowed to perform an action.
    """

    db = SessionLocal()

    try:
        # Validate input
        if not isinstance(action, str) or not action.strip():
            return {
                "decision": "BLOCK",
                "reason": "Invalid action."
            }

        # Check whether agent exists
        agent = db.query(Agent).filter_by(
            id=agent_id
        ).first()

        if agent is None:
            return {
                "decision": "BLOCK",
                "reason": "Agent not found."
            }

        # Fetch agent policy
        policy = (
            db.query(Policy)
            .filter_by(agent_id=agent_id)
            .order_by(Policy.id.desc())
            .first()
        )

        if policy is None:
            return {
                "decision": "BLOCK",
                "reason": "No security policy found."
            }

        # Read policy rules
        rules = policy.rules

        if not isinstance(rules, dict):
            return {
                "decision": "BLOCK",
                "reason": "Invalid security policy."
            }

        allowed_actions = rules.get("allowed_actions", [])
        blocked_actions = rules.get("blocked_actions", [])

        if not isinstance(allowed_actions, list) or not isinstance(blocked_actions, list):
            return {
                "decision": "BLOCK",
                "reason": "Invalid action rules."
            }

        # Blocked actions always take priority
        if action in blocked_actions:
            return {
                "decision": "BLOCK",
                "reason": "Action is explicitly blocked by security policy."
            }

        # Allow only explicitly permitted actions
        if action in allowed_actions:
            return {
                "decision": "ALLOW",
                "reason": "Action is permitted by security policy."
            }

        # Default: deny unknown actions
        return {
            "decision": "BLOCK",
            "reason": "Action is not allowed by security policy."
        }

    except Exception:
        return {
            "decision": "BLOCK",
            "reason": "Policy verification failed."
        }

    finally:
        db.close()
