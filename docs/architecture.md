# Architecture

PyPython runs as two containers that Docker Compose starts together: the app and a PostgreSQL database. This page shows the parts and how they are connected.

The stack has two tiers: the app and the database. There is no proxy in front, so the `app` service publishes port 8080 itself, and the database port is not published at all.

![System diagram: browser, app container, db container, volume db-data and the .env file](architecture.png)

## The parts

| Part      | What it is                                             | Defined in                     |
| --------- | ------------------------------------------------------ | ------------------------------ |
| Browser   | The player; opens the start page.                      | -                              |
| `app`     | FastAPI app on port 8000, shows the page, stores data. | `Dockerfile`, `compose.yaml`   |
| `db`      | PostgreSQL 16, the official image.                     | `compose.yaml`                 |
| `db-data` | Named volume: the database files live here.            | `compose.yaml`                 |
| `.env`    | Database login; never committed.                       | `.env.example` shows the names |

## How they are connected

1. The browser sends requests to `http://localhost:8080`. Docker forwards port 8080 on the computer to port 8000 in the `app` container (`ports: "8080:8000"`).
2. The `app` container reaches the database by the service name `db` on port 5432. Compose puts both containers in one private network, so the name `db` works there. Port 5432 is not published: nothing outside Docker can reach the database.
3. The `db` container writes its files to `/var/lib/postgresql/data`, which is the volume `db-data`. Removing the containers (`docker compose down`) keeps the volume, so the data survives. Only `docker compose down -v` deletes it.
4. Compose reads `.env` and passes the values to both services. `app` gets them as the address `DATABASE_URL`, and `db` uses them to create the user, the password and the database on its first start. The login is not written into the image or into Git.

## What happens at start

1. `docker compose up -d --build` builds the image of `app` from the `Dockerfile`.
2. `depends_on` starts `db` before `app`.
3. The first request creates the tables if they do not exist yet. The code for this is in `app/storage.py`.

## Data model

![Data model: users have many scores, entries stand alone](data-model.png)

- `users`: one row per player (`username`, unique whatever the upper and lower case, and `high_score`).
- `scores`: one row per finished game (`score`, `mode`, and `user_id` pointing to `users`). One user has many scores.
- `entries`: the entries of the "Things to bring" example (`thing`, `person`). It has no link to the other tables.

See also [container.md](container.md) for the reasons behind the `Dockerfile` and [operations.md](operations.md) for the commands to run and fix the app.
