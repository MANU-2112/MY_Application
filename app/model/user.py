
from sqlalchemy import Column, Integer, String, DateTime
from app.configuration.database import Base


class User(Base):
    __tablename__ = "user_details"

    user_id = Column(Integer, primary_key=True)
    username = Column(String)
    mobile = Column(String)
    email = Column(String)
    password_hash = Column("Password_Hash", String)
    status = Column("Status", String)
    created_date = Column(DateTime)
    updated_date = Column(DateTime)
