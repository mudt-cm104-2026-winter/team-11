# Operations

How to run PyPython with Docker Compose and what to do when something goes wrong.
All commands are run in the top folder of the repository.

## Overview

**Which services, and what are they for?** There are two. `app` is the web app (FastAPI): it shows the start page and stores and reads the data. `db` is PostgreSQL 16, the database that keeps the data.

**Where does the data live, and why does it survive `down` and `up`?** The database writes its files to `/var/lib/postgresql/data` in the `db` container. That folder is the named volume `db-data`, which Docker keeps outside the container. `docker compose down` removes the containers but not the volume, so a new `db` container finds the old files. Only `docker compose down -v` deletes them.

**Where does the password come from?** From the file `.env` next to `compose.yaml`. `.env` is not in Git (it is in `.gitignore`, and in `.dockerignore`, so it is not in the image either). `.env.example` shows the names with placeholders. `compose.yaml` only refers to the values, as `${POSTGRES_PASSWORD}`, and passes them to `app` and `db`.

## Start

```
[ -f .env ] || cp .env.example .env
docker compose up -d --build
```

Then open http://localhost:8080. `.env` holds the database login and is never committed. The first command copies the example only if `.env` does not exist yet, so an existing `.env` is never overwritten: a different password would no longer match the one stored in the database volume.
`-d` runs the containers in the background.

## See what is running

```
docker compose ps
```

Two services should be `running`: `app` (the game) and `db` (PostgreSQL).

## Read the logs

```
docker compose logs app
docker compose logs db
docker compose logs -f app
```

`-f` keeps following new lines. Stop it with `Ctrl+C`.

## Stop and start a service

```
docker compose stop db
docker compose start db
```

While `db` is stopped, the page that needs the database shows an error. After `start` it works again.

## Restart a service

```
docker compose restart app
```

## Stop everything

```
docker compose down
```

This removes the containers but keeps the data, because the database files live in the named volume `db-data`. `docker compose up -d` brings everything back with the same entries.

## Update after a code change

```
git pull
docker compose up -d --build
```

## Look at the data

```
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

Then for example `SELECT * FROM entries;`. Leave with `\q`.

## Reset: delete all data

```
docker compose down -v
```

`-v` also deletes the volume `db-data`. All entries and scores are lost. Use it only on purpose.

## When something goes wrong

| Problem                                   | What to check                                                                                           |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| The page does not open                    | `docker compose ps`: are both services running? Then `docker compose logs app`.                         |
| `docker compose` cannot connect to Docker | Docker Desktop is not running. Start it and try again.                                                  |
| Port 8080 is already in use               | Stop the other program, or change the left number in `ports:` in `compose.yaml`.                        |
| The app shows a database error            | `docker compose ps`: is `db` running? If not, `docker compose start db`.                                |
| Wrong password after changing `.env`      | The database keeps the old password in its volume. Run `docker compose down -v` once, then start again. |
