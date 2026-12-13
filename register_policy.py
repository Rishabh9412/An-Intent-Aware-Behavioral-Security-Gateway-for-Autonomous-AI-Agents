
from database.connection import SessionLocal
from database.models import Agent, Policy

db = SessionLocal()

try:
    # Find our registered AI agent
    agent = db.query(Agent).filter_by(
        name="File Summarizer"
    ).first()

    if agent is None:
        print("File Summarizer agent not found!")
    else:
        # Define security permissions
        permissions = {
            "allowed_actions": [
                "read_file",
                "summarize_file"
            ],
            "blocked_actions": [
                "delete_file",
                "send_file_external",
                "read_unauthorized_file"
            ]
        }

        # Create security policy
        policy = Policy(
            agent_id=agent.id,
            policy_name="File Summarizer Default Policy",
            rules=permissions
        )

        db.add(policy)
        db.commit()
        db.refresh(policy)

        print("Security policy registered successfully!")
        print("Policy ID:", policy.id)
        print("Agent:", agent.name)
        print("Permissions:", policy.rules)

except Exception as error:
    db.rollback()
    print("Policy registration failed!")
    print(error)

finally:
    db.close()
