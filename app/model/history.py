
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.configuration.database import Base


class History(Base):
    __tablename__ = "History"


    h_id = Column(Integer, primary_key=True)
    user_id = (Column
        (
        Integer,
        ForeignKey("user_details.user_id")
        ))
    question = Column("Questions", String)
    response = Column("LLM_response", String)
    created_date = Column(DateTime)
    updated_date = Column(DateTime)
    status = Column("Status", String)
