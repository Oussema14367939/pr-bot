# pr-bot

An AI agent that reviews pull requests automatically.

When a pull request is opened or updated, a GitHub Actions workflow fetches the
changed files, sends them to DeepSeek for review, and posts the feedback as a
comment. Developers can reply to the bot and receive follow-up answers in the
same thread, generated with Gemini.

Review results are stored in PostgreSQL and can be viewed through a Flask API
and React dashboard.

Built during a summer internship at Talan Tunisie (2025).

## How it works

1. A pull request is opened or updated on GitHub.
2. GitHub Actions runs the bot with GitHub App credentials.
3. The bot retrieves the changed files and builds a review prompt.
4. DeepSeek analyzes the changes and generates review feedback.
5. The bot comments on the pull request and stores the result in the database.
6. The Flask API serves review data to the React dashboard.

## Tech stack

Python · GitHub Actions · GitHub App API · DeepSeek API · Gemini API · Flask · React · PostgreSQL

## Project structure

| Path | Role |
|---|---|
| `.github/workflows/` | Workflows for pull request reviews, comment replies, and SonarCloud |
| `bot.py`, `main.py` | Review process entry points |
| `get_modified_files.py` | Fetches files changed in a pull request |
| `generate_comment.py` | Builds the review prompt and calls DeepSeek |
| `post_comment.py`, `reply_bot.py` | Posts reviews and handles Gemini-powered replies |
| `auth.py`, `get_installation_id.py` | GitHub App authentication helpers |
| `app/` | Flask API, database models, and dashboard assets |
| `pr-helper-frontend/` | React dashboard |

## Configuration

Add `APP_ID`, `INSTALLATION_ID`, `PRIVATE_KEY`, `DEEPSEEK_API_KEY`, and
`DATABASE_URL` as GitHub Actions repository secrets. Keep private keys and
other credentials out of the repository history; revoking an exposed
credential is not a substitute for removing it from the repository.

For local development, create a `.env` file with `APP_ID`, `INSTALLATION_ID`,
`PRIVATE_KEY_PATH`, `DEEPSEEK_API_KEY`, and `DATABASE_URL`, and place the
private key at the path specified by `PRIVATE_KEY_PATH`. Install dependencies
with `pip install -r requirements.txt`, then start the API with `python run.py`.
The Flask app creates the database tables on startup.
