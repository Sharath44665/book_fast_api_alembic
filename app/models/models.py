from sqlalchemy import Column, Integer, String, Float

from app.core.database import Base


class Book(Base):
    __tablename__ = 'book_api_two'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=True)
    author = Column(String(255), nullable=True)
    genre = Column(String(255), nullable=True)
    price = Column(Float)
    pages = Column(Integer, nullable=True)