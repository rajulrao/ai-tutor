# AI Tutor: Class 8 Algebra
Streamlit app with Learn, Practice, Quiz and Progress modes. Questions and marking are computed in Python; Gemini explains concepts, doubts and mistakes.

## Run on Windows (VS Code)
Unzip, then use File > Open Folder on `ai-tutor`. Keep the folder structure as it is. Open Terminal and run:

    py -m venv venv
    venv\Scripts\python -m pip install -r requirements.txt
    copy .env.example .env
    (edit .env and paste your gemini API key)
    venv\Scripts\python -m pytest -q
    venv\Scripts\python -m streamlit run app.py

## Upload to GitHub
Create an empty public repository named `ai-tutor` on github.com (no README), then:

    git init
    git add .
    git status        (.env must NOT be listed)
    git commit -m "AI algebra tutor"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/ai-tutor.git
    git push -u origin main

## Host it (Streamlit Community Cloud)
On share.streamlit.io, sign in with GitHub, create an app from this repository with main file `app.py`, and under Advanced settings > Secrets add:

    GEMINI_API_KEY = "your-key"

GitHub Pages cannot run Python. Anyone using a public app spends your API credit, so set a spending limit.

## Structure
`app.py` UI, `tutor/` questions, checker and gemini client, `database/` SQLite schema and access, `tests/` pytest suite, `docs/` report.

Progress is matched by name (no login) and may reset when the hosted app restarts.
