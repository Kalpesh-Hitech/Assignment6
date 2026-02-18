from database import Base
from sqlalchemy import Column, DateTime,Integer,String,Boolean
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(50), unique=True)
    password = Column(String(100))
    otp=Column(String(6),nullable=True)
    isvalid=Column(Boolean,default=False)
    is_active=Column(Boolean,default=True)
    reset_token=Column(String(200),nullable=True) 
    reset_token_expiry =Column(DateTime(timezone=True),nullable=True)