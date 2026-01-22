from sqlalchemy import Column, Integer, String, Text, Boolean
from database import Base

class Item(Base):
    __tablename__ = "todo_item"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, unique=True, index=True)
    description = Column(Text)
    completed = Column(Boolean, default=False)