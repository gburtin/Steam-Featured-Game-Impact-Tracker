# Dockerize plan

1. docker/ layout

docker/
  app.Dockerfile
docker-compose.yml


2. app.Dockerfile — single-stage is fine for this project size:

FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
CMD ["python", "-m", "src.main"]
No multi-stage build needed — that's over-engineering for a learning project this size.


3. docker-compose.yml — two services:

db: postgres:16, named volume pgdata:/var/lib/postgresql/data, env vars for user/pass/db from .env, a healthcheck (pg_isready).
app: builds from app.Dockerfile, env_file: .env, depends_on: db: condition: service_healthy, bind-mounts ./data:/app/data and ./logs:/app/logs (these are outputs you want on the host, not baked into the image or hidden in a volume).


4. Networking — inside compose, app connects to Postgres via hostname db (the service name), port 5432 — not localhost. This is usually the first "aha" moment with Docker networking, worth doing deliberately rather than copy-pasting past it.


5. Config — add POSTGRES_HOST=db, POSTGRES_PORT=5432, POSTGRES_DB, POSTGRES_USER, POSTGRES_PASSWORD to .env.example; your DB connection code should read these instead of hardcoding.


6. Schema bootstrap — mount sql/schema.sql into /docker-entrypoint-initdb.d/ on the db service so docker compose up creates tables on first run. This also forces you to actually write schema.sql, which you need regardless.


7. Cron, once the above works — keep it simple per your own plan: either (a) a host crontab entry running docker compose run --rm app python -m src.main, or (b) a tiny second container running system cron that execs into app. (a) is simpler and matches your "avoid over-engineering" principle — I'd start there.


8. Validate incrementally — get db alone running and reachable via psql first, then get app building and importing, then wire them together. Don't write the full compose file in one shot; each piece failing separately teaches you more than a big-bang failure.
