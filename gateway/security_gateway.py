
from intent.intent_analyzer import check_intent
from security.policy_engine import check_action
from behavior.behavior_analyzer import check_behavior

from database.connection import SessionLocal
from database.models import SecurityLog


def save_security_log(
    agent_id: int,
    action: str,
    decision: str,
    reason: str
) -> None:
    """
    Save security decisions in PostgreSQL.
    """

    db = SessionLocal()

    try:
        log_entry = SecurityLog(
            agent_id=agent_id,
            action=action,
            decision=decision,
            reason=reason
        )

        db.add(log_entry)
        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def authorize_action(
    agent_id: int,
    intent_id: int,
    action: str,
    filename: str
) -> dict:
    """
    Verify an agent's proposed action using all
    three security layers before execution.
    """

    try:
        # Layer 1: Intent verification
        intent_result = check_intent(
            agent_id,
            intent_id,
            action,
            filename
        )

        if intent_result["decision"] != "ALLOW":
            result = {
                "decision": "BLOCK",
                "layer": "Intent Analyzer",
                "reason": intent_result["reason"]
            }

        else:
            # Layer 2: Policy verification
            policy_result = check_action(
                agent_id,
                action
            )

            if policy_result["decision"] != "ALLOW":
                result = {
                    "decision": "BLOCK",
                    "layer": "Policy Engine",
                    "reason": policy_result["reason"]
                }

            else:
                # Layer 3: Behaviour verification
                behavior_result = check_behavior(
                    agent_id,
                    intent_id,
                    action,
                    filename
                )

                if behavior_result["decision"] != "ALLOW":
                    result = {
                        "decision": "BLOCK",
                        "layer": "Behaviour Analyzer",
                        "reason": behavior_result["reason"]
                    }

                else:
                    result = {
                        "decision": "ALLOW",
                        "layer": "All Security Layers",
                        "reason": "Action passed all security checks."
                    }

        # Save security decision
        save_security_log(
            agent_id,
            action,
            result["decision"],
            result["layer"] + ": " + result["reason"]
        )

        return result

    except Exception:
        # Fail closed if gateway verification or logging fails
        return {
            "decision": "BLOCK",
            "layer": "Security Gateway",
            "reason": "Security verification or logging failed."
        }
