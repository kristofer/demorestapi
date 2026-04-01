from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import declarative_base, relationship, Session, sessionmaker
from pydantic import BaseModel
from typing import Optional
from pathlib import Path
import uvicorn

# ── Database setup ────────────────────────────────────────────────────────────
DATABASE_URL = "sqlite:///./library.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# ── ORM Models ────────────────────────────────────────────────────────────────
class Author(Base):
    __tablename__ = "authors"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    bio = Column(Text, nullable=True)
    books = relationship("Book", back_populates="author", cascade="all, delete-orphan")


class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    year = Column(Integer, nullable=True)
    genre = Column(String(50), nullable=True)
    author_id = Column(Integer, ForeignKey("authors.id"), nullable=False)
    author = relationship("Author", back_populates="books")


Base.metadata.create_all(bind=engine)


# ── Pydantic Schemas ──────────────────────────────────────────────────────────
class BookBase(BaseModel):
    title: str
    year: Optional[int] = None
    genre: Optional[str] = None

class BookCreate(BookBase):
    author_id: int

class BookOut(BookBase):
    id: int
    author_id: int
    class Config:
        from_attributes = True

class AuthorBase(BaseModel):
    name: str
    bio: Optional[str] = None

class AuthorCreate(AuthorBase):
    pass

class AuthorOut(AuthorBase):
    id: int
    books: list[BookOut] = []
    class Config:
        from_attributes = True


# ── Dependency ────────────────────────────────────────────────────────────────
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ── App ───────────────────────────────────────────────────────────────────────
app = FastAPI(title="Library API", description="One-to-many: Authors → Books", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api-tester", tags=["Utility"])
def get_api_tester():
    tester_path = Path(__file__).resolve().parent / "api_tester.html"
    if not tester_path.exists():
        raise HTTPException(status_code=404, detail="api_tester.html not found")
    return FileResponse(
        tester_path,
        media_type="text/html",
        headers={"Cache-Control": "no-store, no-cache, must-revalidate"},
    )


# ── Author routes ─────────────────────────────────────────────────────────────
@app.get("/authors", response_model=list[AuthorOut], tags=["Authors"])
def list_authors(db: Session = Depends(get_db)):
    return db.query(Author).all()

@app.get("/authors/{author_id}", response_model=AuthorOut, tags=["Authors"])
def get_author(author_id: int, db: Session = Depends(get_db)):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    return author

@app.post("/authors", response_model=AuthorOut, status_code=201, tags=["Authors"])
def create_author(payload: AuthorCreate, db: Session = Depends(get_db)):
    author = Author(**payload.model_dump())
    db.add(author)
    db.commit()
    db.refresh(author)
    return author

@app.put("/authors/{author_id}", response_model=AuthorOut, tags=["Authors"])
def update_author(author_id: int, payload: AuthorCreate, db: Session = Depends(get_db)):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    for k, v in payload.model_dump().items():
        setattr(author, k, v)
    db.commit()
    db.refresh(author)
    return author

@app.delete("/authors/{author_id}", status_code=204, tags=["Authors"])
def delete_author(author_id: int, db: Session = Depends(get_db)):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    db.delete(author)
    db.commit()


# ── Book routes ───────────────────────────────────────────────────────────────
@app.get("/books", response_model=list[BookOut], tags=["Books"])
def list_books(db: Session = Depends(get_db)):
    return db.query(Book).all()

@app.get("/books/{book_id}", response_model=BookOut, tags=["Books"])
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.get("/authors/{author_id}/books", response_model=list[BookOut], tags=["Books"])
def list_books_by_author(author_id: int, db: Session = Depends(get_db)):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    return author.books

@app.post("/books", response_model=BookOut, status_code=201, tags=["Books"])
def create_book(payload: BookCreate, db: Session = Depends(get_db)):
    author = db.query(Author).filter(Author.id == payload.author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    book = Book(**payload.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

@app.put("/books/{book_id}", response_model=BookOut, tags=["Books"])
def update_book(book_id: int, payload: BookCreate, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    for k, v in payload.model_dump().items():
        setattr(book, k, v)
    db.commit()
    db.refresh(book)
    return book

@app.delete("/books/{book_id}", status_code=204, tags=["Books"])
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(book)
    db.commit()


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
