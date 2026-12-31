# AI Tutor: Class 8 Algebra
Streamlit app with Learn, Practice, Quiz and Progress modes. Questions and marking are computed in Python; Gemini explains concepts, doubts and mistakes.

**Live app:** https://rajul-ai-tutor.streamlit.app/

If the app is asleep, click the wake-up button and wait a moment. You don't need an API key to use the live app.

## Get a free Gemini API key
Needed only to run the AI features on your own computer or your own deployment.

1. Sign in at https://aistudio.google.com with a Google account.
2. Open "Get API key" and create a key.
3. Add it to `.env` or Streamlit Secrets as shown below.

Never commit `.env` or share your key. Free-tier limits apply, and Google may use free-tier prompts to improve its products.

## Run on Windows (VS Code)
Unzip or clone the project, then use File > Open Folder on `ai-tutor`. Keep the folder structure as it is. Open Terminal and run:

    py -m venv venv
    venv\Scripts\python -m pip install -r requirements.txt
    copy .env.example .env

Edit `.env`, set `GEMINI_API_KEY=your-key` and save. Then run:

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

GitHub Pages cannot run Python. Anyone using a public app uses your Gemini quota.

## Structure
`app.py` UI, `tutor/` questions, checker and Gemini client, `database/` SQLite schema and access, `tests/` pytest suite.

Progress is matched by name (no login) and may reset when the hosted app restarts.