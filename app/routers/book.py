from typing import List, Dict, Any

from fastapi import APIRouter, Query, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.crud.BookCrud import bookCrud
from app.schemas.bookSchema import Book, BookCreate, BookUpdate

router = APIRouter(prefix="/book", tags=["book"])

@router.get("/all", response_model=List[Book])
async def getAllBooks(
        db: AsyncSession = Depends(get_db),
        skip: int = Query(0,ge=0),
        limit: int = Query(100,ge=1, le=100)
):
    bookData= await bookCrud.getAllBooks(db=db, skip=skip, limit=limit)
    return bookData

@router.get("/{id}", response_model=Book)
async def getBookById(id: int, db: AsyncSession = Depends(get_db)):
    book = await bookCrud.getBook(db=db, book_id=id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{id} not found")
    return book

@router.post("/create", response_model=Book, status_code=status.HTTP_201_CREATED)
async def createBook(bookIn: BookCreate, db: AsyncSession = Depends(get_db)):
    book = await bookCrud.createBook(db=db, book=bookIn)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"message": "Failed to create book", "data": None}
        )
    return book


@router.put("/update/{id}", response_model=Book)
async def updateBook(id:int, bookIn: BookUpdate, db: AsyncSession = Depends(get_db)):
    book = await bookCrud.updateBook(db=db, bookId=id, book=bookIn)
    if book is None:
        raise HTTPException(status_code=404,detail=f"{id} not found")
    return book

@router.delete("/delete/{id}", response_model=Book)
async def deleteBook(id:int, db: AsyncSession = Depends(get_db)):
    book = await bookCrud.deleteBook(db=db, bookId=id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{id} not found")
    return book