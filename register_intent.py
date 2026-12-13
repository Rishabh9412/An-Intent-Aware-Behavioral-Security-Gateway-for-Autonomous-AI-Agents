
from database.connection import SessionLocal
from database.models import Agent, IntentPlan

db = SessionLocal()

try:
    # Find our AI agent
    agent = db.query(Agent).filter_by(
        name="File Summarizer"
    ).first()

    if agent is None:
        print("File Summarizer agent not found!")

    else:
        # User's original request
        user_request = "Summarize report.txt"

        # Expected actions for this task
        planned_actions = {
            "actions": [
                {
                    "action": "read_file",
                    "file": "report.txt"
                },
                {
                    "action": "summarize_file",
                    "file": "report.txt"
                }
            ]
        }

        # Create intent plan
        intent = IntentPlan(
            agent_id=agent.id,
            user_request=user_request,
            planned_actions=planned_actions
        )

        db.add(intent)
        db.commit()
        db.refresh(intent)

        print("Intent plan saved successfully!")
        print("Intent ID:", intent.id)
        print("User Request:", intent.user_request)
        print("Planned Actions:", intent.planned_actions)

except Exception as error:
    db.rollback()
    print("Intent plan creation failed!")
    print(error)

finally:
    db.close()
