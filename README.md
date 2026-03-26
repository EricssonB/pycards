# Flashcards — Deploying the App

This repository runs a minimal Flask flashcards app (`app.py`) and a browser frontend served from `templates/index.html`.

Quick deploy options

- Render (recommended):
  1. Push this repo to GitHub.
  2. Create a new **Web Service** on Render and connect your GitHub repo.
  3. Set the build and start commands (Render usually auto-detects Python): Start command: `gunicorn app:app`.
  4. Deploy — Render provides an HTTPS URL.

- Heroku:
  1. Install the Heroku CLI and login: `heroku login`.
  2. Create app and push:
     ```bash
     pip install -r requirements.txt
     git add requirements.txt Procfile
     git commit -m "prepare for deploy"
     heroku create
     git push heroku main
     heroku open
     ```

Local testing

1. Install dependencies locally:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run locally (dev server):
```bash
python3 app.py
# or for LAN access (temporary):
# app.run(host="0.0.0.0", debug=True)
```

Notes
- The app currently stores cards in memory (`deck`), so data will be lost on restart. Consider adding SQLite or other persistence for production.
- Use ngrok for quick temporary public URLs when testing locally.
