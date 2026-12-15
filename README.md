# PyPython

## What this is

PyPython is a Snake game for the browser, written in Python. The snake looks like a real python. There are two game modes: in **Classic** mode, hitting a wall ends the game; in **Teleport** mode, the snake comes out on the opposite side instead. Four kinds of food are worth 10, 30, 50 and 100 points, and each game mode has its own top 10 list with one best score per player.

It is for anyone who wants a quick game with a high score list.

**Where we are:** the server part (players, scores and the top 10) is built first and lives in this repository. The game screens are planned in the epic "Game Engine and Browser Interface" and are not in the repository yet. Until then, the start page is still the example page from the template.

## How to run it

### Option 1: Docker Compose (recommended)

You need Docker and Docker Compose installed.
The Docker image for Stage 2 is `stbuerak/team-11:stage-2`.

From the root of the repository, create your local environment file:

```bash
cp .env.example .env
# This should only be executed during the setup to prevent accidentally overwriting .env #
```

Edit `.env` and set your PostgreSQL credentials:

- `POSTGRES_USER`: database username.
- `POSTGRES_PASSWORD`: database password.
- `POSTGRES_DB`: database name.

Never commit the `.env` file to GitHub. The `.env.example` file contains example values only.

Start the application and database:

```bash
docker compose up -d --build
```

Check that both services are running:

```bash
docker compose ps
```

Open http://localhost:8080 in your browser.

To stop the application:

```bash
docker compose down
```

PostgreSQL stores its data in the named volume `db-data`, so data survives when the containers are stopped and recreated.

Do not use `docker compose down -v` unless you intend to delete the stored database data.

If a required environment variable is missing or empty, Docker Compose reports an error. Check your `.env` file against `.env.example`.

Changing the password in `.env` does not automatically change the password of an already initialized PostgreSQL database.

### Option 2: Run locally with Python

You need Python 3.10 or newer and access to a running PostgreSQL database.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Set the `DATABASE_URL` environment variable to point to your PostgreSQL database.

For example, when PostgreSQL is running locally on port 5432:

```bash
export DATABASE_URL="postgresql://USERNAME:PASSWORD@localhost:5432/DATABASE"
uvicorn app.main:app --reload
```

Replace the example credentials with your actual database credentials.

Then open http://127.0.0.1:8000 in your browser. Stop it with `Ctrl+C`.

## Team

| GitHub | Role |
|---|---|
| StBuerak | Backend: database, API and tests |
| dru-pixel | Page and login |
| THIRD-USERNAME | Documentation |

## How we work

- Every piece of work starts as an issue on our board. Issues are grouped in three epics, and each issue is a sub-issue of one of them.
- One branch per issue, named after it, for example `issue-9-api-endpoints`.
- Nobody pushes to `main`. Every change is a pull request that says what changed and why, and closes its issue with `closes #n`.
- Every pull request needs one approval from another team member. The reviewer reads the **Files changed** tab, comments on lines, and uses **Request changes** when something must be fixed. The author fixes it, and then the reviewer approves.
- The author merges after the approval. Every pull request adds one line to `CHANGELOG.md`.
- If two branches change the same line, the author of the second pull request merges `main` into their branch on their own laptop (`git fetch`, `git merge origin/main`), fixes the conflict and pushes.
- Commit messages say what changed, in small steps.

## Sources

- 2026-11-25: course sheets "Team Project and Assessment 1" and "Assessment 1: ten steps to stage-1", used for the Git process, the board and the README sections.
- 2026-12-15: course sheets "Team Project and Assessment 2", "Session 07, Lab 2: Your Team's Stack (Jigsaw)" and "Expert Sheet B", used for Docker Compose configuration, environment variables and validation requirements.

## Use of AI

- 2026-11-11: Claude (Anthropic), used to develope the first version of the Snake game in Python (rules, pixel-art look, login, leaderboard), checked by running and playing it
- 2026-11-12: Claude, used to improve the game (one score per player on the leaderboard, ranking effects, spacing of the food list), checked by running and playing it
- 2026-11-23: Claude, used to turn the game into a web app whose game code runs in the browser, with a backend for players and scores, checked by running it in the browser
- 2026-11-24: Claude, used to explain how to run it and to keep the backend in Python, checked by running it
- 2026-11-25: Claude, used to adapt the backend (`app/storage.py`, `app/main.py`) and tests to our FastAPI template, to split the game into small pieces (`app/static/game/`) and to plan the issues, epics and pull requests, checked by a teammate's review of each pull request
- 2026-11-26: Claude, used to explain the Git and GitHub steps and to draft pull request examples when needed, CHANGELOG lines, review comments and the first draft of this README, checked by doing the steps ourselves and reading the result on github.com
- 2026-12-15: ChatGPT (OpenAI), used to explain Docker Compose environment variables, create the environment configuration, troubleshoot YAML syntax, guide configuration and persistence testing, and draft README updates. Checked by validating the Compose configuration, testing missing credentials, running both containers and confirming that a PostgreSQL test entry survived container recreation.

AI tools did not push, merge, review or approve anything. The branches, pull requests, reviews and merges were made by the team.
