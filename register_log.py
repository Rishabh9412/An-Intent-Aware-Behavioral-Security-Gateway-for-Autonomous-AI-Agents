
from database.connection import SessionLocal
from database.models import Agent, SecurityLog

db = SessionLocal()

try:
    agent = db.query(Agent).filter_by(
        name="File Summarizer"
    ).first()

    if agent is None:
        print("Agent not found!")

    else:
        # Example security decision
        log = SecurityLog(
            agent_id=agent.id,
            action="delete_file",
            decision="BLOCK",
            reason="Action is not permitted by agent security policy."
        )

        db.add(log)
        db.commit()
        db.refresh(log)

        print("Security log saved successfully!")
        print("Log ID:", log.id)
        print("Action:", log.action)
        print("Decision:", log.decision)
        print("Reason:", log.reason)

except Exception as error:
    db.rollback()
    print("Security log creation failed!")
    print(error)

finally:
    db.close()
