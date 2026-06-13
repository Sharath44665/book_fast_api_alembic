from pydantic import BaseModel, ConfigDict


class BookBase(BaseModel):
    title: str
    author: str
    genre: str | None = None
    price: float | None
    pages: int | None = None


class BookCreate(BookBase):
    pass


class Book(BookBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
    # class Config:
    #     orm_mode = True

class BookUpdate(BookBase):
    title: str
    author: str
    # genre: str
    # price: float
# class BookResponse(BaseModel):
#     id: int
#     message: str
#     data: Book
