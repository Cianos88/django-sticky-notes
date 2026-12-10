# Sticky Notes

A Django application for creating, viewing, editing and deleting notes.

## Features

- Add notes with a title and content.
- View saved notes on the main page.
- Edit and delete notes.

## Requirements

- Python 3
- The packages listed in `requirements.txt`

## Setup

Run these commands from the project folder (the folder containing `manage.py`):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in a browser.

## Run the tests

With the virtual environment active, run:

```bash
python manage.py test notes
```

## Database

The project uses SQLite. The `migrate` command creates the local database and its tables. The local database file is excluded from Git.

The included Django secret key fallback is for local development only. Set a private `DJANGO_SECRET_KEY` environment variable before using the project outside local development.
