# Book Catalog API

A simple Flask backend API for managing a library book catalog for the QSkill Internship (Slab 1).

## Features
- Add a book (`POST /books`)
- View all books (`GET /books`)
- Get a book by ID (`GET /books/<id>`)
- Update a book (`PUT /books/<id>`)
- Delete a book (`DELETE /books/<id>`)
- Search books by `title` or `author`

## Book Fields
- `title`
- `author`
- `genre`
- `publicationYear`
- `availability`

## How to Run
1. Open the `book_catalog_api` folder in VS Code.
2. Start the Flask server:
   ```bash
   .\venv\Scripts\python.exe app.py