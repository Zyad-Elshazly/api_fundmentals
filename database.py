from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

#DATABASE_URL = "mysql+pymysql://root:25JANb@ck@localhost:3306/testdb"

engine = create_engine(f"mysql+pymysql://ApiUser:"f"Your_Password"f"@localhost:3306/testdb")

## Create session
LocalSession = sessionmaker(bind=engine,autoflush=False,autocommit=False)

# Dependency — this is the FastAPI way to manage DB sessions
def get_db():
    db = LocalSession() # create a channel between app and database.
    try:
        yield db        # give the session to the endpoint
    finally:
        db.close()      # always close it after the request


