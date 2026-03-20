# ShortLink - URL Shortener

A clean, fast, and beautiful URL shortener built with Flask + SQLite.

## Features
- Modern responsive UI with Tailwind CSS
- Instant short URL generation
- Permanent storage in SQLite
- Copy to clipboard with toast notification
- Recent links history (saved in browser)
- Clean redirect

## Tech Stack
- Python + Flask
- Flask-SQLAlchemy + SQLite
- Tailwind CSS

## How to Run

1. Clone the repo
2. `cd url-shortener`
3. `python -m venv venv`
4. Activate venv:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
5. `pip install -r requirements.txt`
6. `python run.py`

Open http://127.0.0.1:5000

## Project Structure
- `app/models.py` → Database & short code logic
- `app/routes.py` → API endpoint + redirect
- `app/templates/index.html` → Frontend