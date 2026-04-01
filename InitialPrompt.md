Started on 1 Apr 2026 with Claude.ai

Needed a small REST API example with a one-to-many relationship (authors to books) using FastAPI, SQLAlchemy, and SQLite. I also wanted a simple visual REST testing tool that doesn't require installation, like Postman. The dataset should include 6 authors and about 20 books for demonstration purposes.

This was the original prompt:
```
I need  a simple one-to-many model of authors to books in python using sqlalchemy, fastapi and written in python with a sqlite3 db as the backend. I want to be able to show a tool like curl and/or a visual REST testing tool like (but not) postman. it should be simple, and have a demo dataset of 6 authors about 20 books.
```

And here is the final result, which includes the FastAPI app, a seed script to populate the database, and a visual REST tester as an HTML file. The README.md provides instructions on how to set everything up and use it.

And things worked, pretty much. The README.md was edited to include instructions for setting up a virtual environment, installing dependencies, seeding the database, and running the app. It also includes examples of how to use curl to interact with the API and how to use the visual REST tester. The app.py was edited to serve the visual REST tester HTML file with appropriate headers to prevent caching.

So:

- show the inital prompt
- show the final result (README.md, app.py, seed.py, api_tester.html
- create a github Repo up on the web
- run the convience commands that Github provides to push the code up to the repo
- edit the README.md to include instructions for setting up a virtual environment, installing dependencies, seeding the database, and running the app. Also include examples of how to use curl to interact with the API and how to use the visual REST tester.
- emphasize that when creating code not in a repo to start with, that you can create a repo on the web and then use the commands it provides to push your local code up to that repo. This is a common workflow when starting a new project.
- show the `curl` commands working after seeding the DB and runnign the app. This demonstrates that the API is working as expected and that the seed data is correctly populated in the database.
- show that `sqlite3 library.db` also works well, allowing you to directly query the database and see the authors and books that were seeded. This is a good way to verify that the data is correctly stored in the SQLite database.
- make the point that SQLite3 can give you a view into the DB when the code isn't working correctly yet.
- then show the visual REST tester working, demonstrating that it can successfully make requests to the API and display the responses. This is a great way to visually confirm that the API endpoints are functioning as expected and that the data is being returned correctly.

