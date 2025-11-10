from sqlmodel import SQLModel, create_engine, Session
#import the settings variable which contains the contents from the .env file
from db.config import settings

#the following string is built from environment variables that are being set in the .env file
DATABASE_URL = f'postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'

engine = create_engine(DATABASE_URL, echo=False) #when echo=True, the commands being sent to the database are output to the console

def drop_tables():
    print('dropping tables')
    SQLModel.metadata.drop_all(engine)
    print('tables dropped')
    
def create_tables():
    print('creating tables')
    SQLModel.metadata.create_all(engine)
    print('tables created')
    

# dependency, we will call this each time we need to connect to the database
def get_db():
    db = Session(engine)
    try:
        yield db
    finally:
        db.close()