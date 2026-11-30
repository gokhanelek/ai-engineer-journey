# Notes CLI

A simple command-line note manager. This is my first Python project,
built while I am moving from frontend development to AI engineering.

## Features
- Add, list, search and delete notes
- Sort notes by id, text or length
- Notes are stored in a JSON file

## Requirements
- Python 3.13
- [uv](https://docs.astral.sh/uv/) for the virtual environment

## Usage
Run the script from the project folder:

```powershell
uv run cli.py
```

Then choose an option from the menu, for example `2` to add a note
or `5` to search for a note.

## Project structure
| File | Responsibility |
| --- | --- |
| `storage.py` | Loads and saves JSON files |
| `notes.py` | Note logic: add, delete, search and sort |
| `cli.py` | Entry point: shows the menu and handles user input |


## API

- This API manages notes, built with FastAPI. It supports creating, listing, retrieving and deleting notes.

### Running the server
- Run the following command from the project root:

\`\`\`powershell
uv run fastapi dev app/api.py
\`\`\`

### Endpoints
| Method | Path | Description |
| --- | --- | --- |
| GET | /health | Checks if the server is running. |
| GET | /notes | Returns all notes. |
| POST | /notes | Creates a new note. |
| GET | /notes/{id} | Returns a single note. |
| DELETE | /notes/{id} | Deletes a note. Returns 204 with no body.|

### Validation
- Pydantic validates the request body and rejects invalid data with a 422 error.
- The response model filters the output and only returns the fields defined in the schema.

## What I learned
- How to split a program into modules and keep each file responsible for one thing
- Python data structures: lists, dictionaries and sets
- List comprehensions and sorting with a `key` function
- Type hints and docstrings
- How to find an off-by-one error
- The difference between a blocking and a non-blocking endpoint in FastAP
- How Pydantic separates input and output models (NoteCreate vs NoteOut)