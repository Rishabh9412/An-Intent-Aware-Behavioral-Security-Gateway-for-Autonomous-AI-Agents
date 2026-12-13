
from database.connection import SessionLocal
from database.models import Agent

# Create database session
db = SessionLocal()

try:
    # Create our first AI agent
    agent = Agent(
        name="File Summarizer",
        description="An AI agent that reads files and generates summaries."
    )

    # Save agent in PostgreSQL
    db.add(agent)
    db.commit()
    db.refresh(agent)

    print("Agent registered successfully!")
    print("Agent ID:", agent.id)
    print("Agent Name:", agent.name)

except Exception as error:
    db.rollback()
    print("Agent registration failed!")
    print(error)

finally:
    db.close()
