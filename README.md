# Lyrical Lab

Lyrical Lab is a Flask-based web app for writing, saving, generating, and critiquing song lyrics. It combines a simple lyrics manager (users, songs, drafts) with AI-powered helpers (lyrics generation, critique, summarization) and several utilities such as a syllable counter and lyric search/embeddings tools.

This README covers how to set up and run the project locally, how to provide the required API key for the AI features, and notes about the database and security.

## Features

- Create, edit, save, list, filter and delete song lyrics
- Draft autosave (StateFold) for in-progress songs
- Syllable counter (uses `pronouncing` + `pyphen` fallback)
- AI lyric generation and critique using an OpenRouter-compatible API client
- Embedding-based lyric search (txtai + sentence-transformers) and basic QA
- Admin and authentication blueprints (Flask-Login)

## Tech stack

- Python 3.8+
- Flask
- Flask-Login, Flask-Migrate, Flask-SQLAlchemy
- pymysql (MySQL connector)
- pronouncing, pyphen (syllable counting)
- requests (HTTP for AI API)
- txtai, transformers, sentence-transformers (optional, for the LyricBot/embedding features)

## Repository layout (important files)

- `app.py` — Flask app factory and extensions initialization
- `run.py` — small wrapper to run the app (`python run.py`)
- `models.py` — SQLAlchemy models (Users, Lyrics, StateFold, Admin)
- `application/` — main blueprints and application logic (routes, templates, static)
- `application/lyrics_n_summarization.py` — OpenRouter-style AI client used for generation/critique
- `ai test/ai_lyric_bot.py` — a local text-mode lyric bot that uses txtai and transformers for embeddings/QA
- `secrets/` — (should contain `.env` with API key). This folder is currently listed in `.gitignore`.

## Quick start (recommended)

1. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies (example list below):

```powershell
pip install Flask Flask-Login Flask-Migrate Flask-SQLAlchemy pymysql pronouncing pyphen requests
# Optional (for embedding/lyric-bot features):
pip install txtai transformers sentence-transformers
```

You can create a `requirements.txt` from the list above if you prefer.

## Configuration and secrets

- Database: `app.create_app()` currently configures SQLAlchemy with a MySQL URI inside `app.py`:

```py
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://conor:02122020@localhost/lyrical_lab'
```

This example contains an embedded username/password and should be changed for your environment. Recommended approaches:

- Replace the hard-coded URI with an environment variable and read it in `app.py` (e.g. `os.environ.get('DATABASE_URL')`).
- Or edit the value to match your MySQL server credentials.

- AI API key: The AI client (`application/lyrics_n_summarization.py`) expects a file named `.env` inside a `secrets` folder relative to that module (e.g. `application/secrets/.env`). Some other scripts use `secrets/.env` relative to their own location, so to avoid confusion place a `.env` file where the AI client expects it.

Create the `.env` file containing the API key only (no key name) — for example:

```
sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Security note: keep this `.env` file out of git (the repo already has `secrets` in `.gitignore`). If you ever committed secret keys, rotate them immediately.

## Database migrations

If you're using Flask-Migrate (already imported in the project):

```powershell
# from repo root, with venv activated
flask db init      # only if migrations/ isn't initialized yet
flask db migrate -m "Initial migration"
flask db upgrade
```

Note: You may need to set `FLASK_APP=run.py` (or export as appropriate) before running the `flask` commands. In PowerShell:

```powershell
$env:FLASK_APP = 'run.py'
$env:FLASK_ENV = 'development'
flask db migrate -m "..."
```

## Run the app (development)

From the repository root with your virtualenv active:

```powershell
python run.py
# or
flask run --host=0.0.0.0 --port=5000
```

Open http://localhost:5000 in your browser.

## AI features

- `generate-lyrics` and `lyrics-critique` routes call the `OpenRouterClient` in `application/lyrics_n_summarization.py`.
- The client posts to https://openrouter.ai and expects a raw API key in `secrets/.env` (see notes above).
- If you prefer environment variables instead of a file, update the client to read `os.environ.get('OPENROUTER_API_KEY')` and set that in your shell.

## Embeddings & LyricBot

- The example `ai test/ai_lyric_bot.py` demonstrates using `txtai` and `transformers` to create an embeddings index and a simple prompt loop. Installing `txtai` and the transformer models may require additional packages and disk space (models are downloaded on first run).

## Security and cleanup

- If you previously committed secrets, removing them from the index (so they won't be included in future commits) can be done with:

```powershell
git rm -r --cached secrets
git rm --cached .env
git commit -m "Stop tracking secrets"
git push origin main
```

- If secrets were pushed to remote history and contain sensitive credentials, rotate them and consider using `git filter-repo` or `BFG Repo-Cleaner` to remove them from history (advanced; many collaborators need to re-clone afterwards).

## Tests

There are no automated tests included currently. Contributions adding unit tests (pytest) or simple integration tests are welcome.

## Contributing

- Open an issue to discuss features or bugs.
- Use feature branches and open pull requests.

## License

This repository is licensed under the MIT License — see the `LICENSE` file.
