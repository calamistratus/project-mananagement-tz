from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine('sqlite:////../database.db')

session = sessionmaker(engine)

def get_session():
    return session