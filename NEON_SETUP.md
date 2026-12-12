# CYBER//NET on Neon and Render

CYBER//NET reads the pooled Neon connection string from `DATABASE_URL`. It never stores the database password in Python source. If `DATABASE_URL` is absent, the server keeps its local SQLite fallback.

## Fast Neon connection

The server keeps one warm connection pool. A request reuses an open connection, so it skips the TLS handshake and login every time.

The pool uses these settings:

- `min_size=1` keeps one connection open.
- `max_size=8` allows eight parallel queries.
- `autocommit=True` removes one round trip from each write.
- `prepare_threshold=None` turns off prepared statements for Neon's pooled endpoint.
- `keepalives` stops Neon from dropping an idle connection.

Set these optional variables to change it:

```
DB_POOL_MIN=1
DB_POOL_MAX=8
DB_POOL_TIMEOUT=10
```

Use the Neon pooled string. It contains `-pooler` in the host name. Keep the direct string only for migrations.

## Local Windows setup

1. Install the Neon CLI if needed: `npm install -g neon`.
2. Run `neon login` and complete the browser sign-in yourself.
3. Link the project: `neon link --project-id round-queen-79389039 -y`.
4. Pull the connection strings: `neon env pull --file .env`.
5. Check that `.env` has `DATABASE_URL` (pooled). Do not share or commit this file.
6. Install dependencies: `py -m pip install -r requirements.txt`.
7. Start the server: `py server.py`.

## Render deploy

The repository has `render.yaml`, `Procfile` and `gunicorn.conf.py`.

1. Push the project to GitHub.
2. Open [render.com](https://render.com) and choose **New > Blueprint**.
3. Select the repository. Render reads `render.yaml`.
4. Add `DATABASE_URL` in **Environment**. Use the pooled Neon string.
5. Deploy when the environment variable is saved.

Render runs:

```
gunicorn -c gunicorn.conf.py server:app
```

The server uses one worker with eight threads. This is required because rooms, teams and analysis state live in one process. More workers would split the rooms.

`/health` answers without a database query. Render uses it for health checks.

The free Render plan sleeps after a period without traffic. The first visit after sleep is slow. Use a paid instance, or send a request to `/health` on a schedule, to keep it warm.

## Guest mode

The login screen has **PLAY AS GUEST**. A guest needs no account and no password.

Guest players can create rooms, join rooms, chat, make teams and play the full game.

Guest progress is not saved. Coins, reputation, hardware and purchased items are lost when the guest leaves.

## Important

- Windows and Render use the same Neon database when both have the same `DATABASE_URL`.
- The server creates the `accounts` table and its case-insensitive username index on startup.
- Existing SQLite database files are left untouched. This change does not copy old SQLite accounts into Neon.
- Account login tokens are held in server memory. Players must log in again after a Render restart.
- Rooms are held in server memory. A restart ends all open rooms.
