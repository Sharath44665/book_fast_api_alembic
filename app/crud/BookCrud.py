from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import Book
from app.schemas import bookSchema


class BookCrud:
    async def getBook(self, db: AsyncSession, book_id: int):
        result = await db.execute(select(Book).filter(Book.id == book_id))
        return result.scalar_one_or_none()

    async def getAllBooks(self, db: AsyncSession, skip: int = 0, limit: int = 100):
        result = await db.execute(select(Book).offset(skip).limit(limit))
        return result.scalars().all()

    async def createBook(self, db: AsyncSession, book: bookSchema.BookCreate):
        dbBook = Book(**book.model_dump())
        db.add(dbBook)
        await db.commit()
        await db.refresh(dbBook)
        return dbBook

    async def updateBook(self, db: AsyncSession, bookId: int, book: bookSchema.BookUpdate):
        # dbBook = await db.execute(select(Book).filter(Book.id == bookId))
        dbBook = await db.execute(select(Book).filter(Book.id == bookId))
        book_instance = dbBook.scalars().first()

        if not book_instance:
            return None

        update_data = book.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(book_instance, key, value)

        await db.commit()
        await db.refresh(book_instance)
        return book_instance

    async def deleteBook(self, db: AsyncSession, bookId: int):
        result = await db.execute(select(Book).filter(Book.id == bookId))
        bookInstance = result.scalar_one_or_none()

        if not bookInstance:
            return None

        await db.delete(bookInstance)
        await db.commit()
        return bookInstance

bookCrud = BookCrud()