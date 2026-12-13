
from database.connection import engine
from database.models import Base

try:
    Base.metadata.create_all(bind=engine)
    print("All database tables created successfully!")

except Exception as error:
    print("Table creation failed!")
    print(error)
