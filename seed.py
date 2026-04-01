"""
seed.py – populate library.db with 6 authors and 21 books.
Run AFTER starting the app (or standalone if the DB already exists).

Usage:
    python seed.py
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Import the ORM models from the app
from app import Base, Author, Book

DATABASE_URL = "sqlite:///./library.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Base.metadata.create_all(bind=engine)
Session = sessionmaker(bind=engine)

AUTHORS = [
    {
        "name": "Ursula K. Le Guin",
        "bio": "American author of speculative fiction, known for the Earthsea cycle and the Hainish universe.",
        "books": [
            {"title": "The Left Hand of Darkness", "year": 1969, "genre": "Science Fiction"},
            {"title": "The Dispossessed",           "year": 1974, "genre": "Science Fiction"},
            {"title": "A Wizard of Earthsea",       "year": 1968, "genre": "Fantasy"},
            {"title": "The Tombs of Atuan",         "year": 1971, "genre": "Fantasy"},
        ],
    },
    {
        "name": "Octavia E. Butler",
        "bio": "Hugo and Nebula award-winning author pioneering Afrofuturism in science fiction.",
        "books": [
            {"title": "Kindred",              "year": 1979, "genre": "Science Fiction"},
            {"title": "Parable of the Sower", "year": 1993, "genre": "Science Fiction"},
            {"title": "Bloodchild",           "year": 1995, "genre": "Science Fiction"},
            {"title": "Dawn",                 "year": 1987, "genre": "Science Fiction"},
        ],
    },
    {
        "name": "Philip K. Dick",
        "bio": "Prolific SF author exploring themes of reality, identity, and the nature of humanity.",
        "books": [
            {"title": "Do Androids Dream of Electric Sheep?", "year": 1968, "genre": "Science Fiction"},
            {"title": "The Man in the High Castle",           "year": 1962, "genre": "Science Fiction"},
            {"title": "A Scanner Darkly",                    "year": 1977, "genre": "Science Fiction"},
        ],
    },
    {
        "name": "N.K. Jemisin",
        "bio": "First author to win the Hugo Award for Best Novel three consecutive years, for the Broken Earth trilogy.",
        "books": [
            {"title": "The Fifth Season",          "year": 2015, "genre": "Fantasy"},
            {"title": "The Obelisk Gate",          "year": 2016, "genre": "Fantasy"},
            {"title": "The Stone Sky",             "year": 2017, "genre": "Fantasy"},
            {"title": "The Hundred Thousand Kingdoms", "year": 2010, "genre": "Fantasy"},
        ],
    },
    {
        "name": "Cormac McCarthy",
        "bio": "Pulitzer Prize-winning novelist known for bleak, lyrical prose and morally complex narratives.",
        "books": [
            {"title": "Blood Meridian",  "year": 1985, "genre": "Western"},
            {"title": "No Country for Old Men", "year": 2005, "genre": "Thriller"},
            {"title": "The Road",        "year": 2006, "genre": "Post-Apocalyptic"},
            {"title": "All the Pretty Horses", "year": 1992, "genre": "Western"},
        ],
    },
    {
        "name": "Toni Morrison",
        "bio": "Nobel laureate whose novels center the African American experience with mythic power.",
        "books": [
            {"title": "Beloved",      "year": 1987, "genre": "Historical Fiction"},
            {"title": "Song of Solomon", "year": 1977, "genre": "Literary Fiction"},
            {"title": "The Bluest Eye", "year": 1970, "genre": "Literary Fiction"},
        ],
    },
]


def seed():
    session = Session()
    if session.query(Author).count() > 0:
        print("Database already seeded. Delete library.db to reseed.")
        session.close()
        return

    for a_data in AUTHORS:
        books_data = a_data.pop("books")
        author = Author(**a_data)
        session.add(author)
        session.flush()  # get author.id
        for b in books_data:
            session.add(Book(author_id=author.id, **b))

    session.commit()
    total_books = session.query(Book).count()
    total_authors = session.query(Author).count()
    print(f"✓ Seeded {total_authors} authors and {total_books} books.")
    session.close()


if __name__ == "__main__":
    seed()
