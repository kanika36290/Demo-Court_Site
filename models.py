from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class QueryLog(Base):
    __tablename__ = 'query_logs'

    id = Column(Integer, primary_key=True)
    case_type = Column(String)
    case_number = Column(String)
    filing_year = Column(String)
    raw_response = Column(String)

# Create SQLite database
engine = create_engine('sqlite:///court_data.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
