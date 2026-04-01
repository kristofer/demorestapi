This is a set of files: the FastAPI app, a seed script, and a slick visual REST tester as an HTML artifact. 
The visual REST tester — a dark, terminal-flavored HTML tool:Four files. 

Here's how to use them:

**Setup & run:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
## okay, to seed the db before the app runs.
python seed.py          # creates library.db with 6 authors / 21 books
python app.py           # starts on http://localhost:8000
```

**Quick start with curl:**
```bash
# All authors (with their books nested)
curl -s http://localhost:8000/authors | python -m json.tool

# Specific author
curl -s http://localhost:8000/authors/1

# Books by a specific author
curl -s http://localhost:8000/authors/2/books

# Create a new book
curl -s -X POST http://localhost:8000/books \
  -H "Content-Type: application/json" \
  -d '{"title":"Fledgling","year":2005,"genre":"Science Fiction","author_id":2}'
```

**Visual tester:** Open `api_tester.html` directly in a browser. It shows every endpoint in a sidebar, lets you click one (prompts for an ID when needed), auto-generates the curl command you can copy, and shows syntax-highlighted JSON responses. No install required.

**What's in the model:**
- `Author` → `Book` is a true one-to-many with cascade delete
- `GET /authors` returns authors with their books nested
- `GET /authors/{id}/books` returns just the books for an author
- Full CRUD on both resources
- FastAPI's `/docs` (Swagger UI) also works out of the box at `http://localhost:8000/docs`

**Model Diagram (Mermaid ERD):**
```mermaid
erDiagram
  AUTHORS ||--o{ BOOKS : has

  AUTHORS {
    int id PK
    string name
    text bio
  }

  BOOKS {
    int id PK
    string title
    int year
    string genre
    int author_id FK
  }
```

This setup gives you a complete, real-world example of a RESTful API with FastAPI, SQLAlchemy, and SQLite, along with a handy visual tester to explore the endpoints.