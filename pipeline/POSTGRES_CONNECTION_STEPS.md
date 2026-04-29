# PostgreSQL Connection Setup (Docker + PowerShell)

This guide captures the exact steps used to establish a working connection to the workshop PostgreSQL database from Windows PowerShell.

## 1) Start PostgreSQL 18 in Docker

From the `pipeline` folder, run:

```powershell
docker run -d --name pg_ny_taxi `
  -e POSTGRES_USER=root `
  -e POSTGRES_PASSWORD=root `
  -e POSTGRES_DB=ny_taxi `
  -v ny_taxi_postgres_data:/var/lib/postgresql `
  -p 5432:5432 `
  postgres:18
```

Important:

- In PowerShell, line continuation uses a backtick `` ` `` (not `\`).
- For `postgres:18`, mount to `/var/lib/postgresql` (not `/var/lib/postgresql/data`).

## 2) Verify container is running

```powershell
docker ps --format "table {{.Names}}\t{{.Ports}}"
```

Expected output includes a container mapped to:

- `0.0.0.0:5432->5432/tcp`

## 3) Verify database access from inside the container

```powershell
# use psql inside container for workshop tasks
docker exec -it youthful_spence psql -U root -d ny_taxi
```

Inside `psql`, run:

```sql
\dt
select now();
```

If this works, the database is healthy and credentials are valid.

## 4) If password auth fails from host tools

Reset the password explicitly:

```powershell
docker exec pg_ny_taxi psql -U root -d ny_taxi -c "ALTER USER root WITH PASSWORD 'root';"
```

Confirm TCP/password auth directly:

```powershell
docker exec -e PGPASSWORD=root pg_ny_taxi psql -h 127.0.0.1 -U root -d ny_taxi -c "select 1;"
```

## 5) Connect from host with pgcli (optional)

If `pgcli` is available in your active environment:

```powershell
.\.venv\Scripts\pgcli.exe -h 127.0.0.1 -p 5432 -u root -d ny_taxi
```

Or with URI:

```powershell
.\.venv\Scripts\pgcli.exe "postgresql://root:root@127.0.0.1:5432/ny_taxi"
```

## Common issues  hit

- **`docker: invalid reference format` / `-e is not recognized`**  
  Cause: Linux-style multiline command (`\`) in PowerShell.  
  Fix: Use backtick `` ` `` or single-line command.

- **`No module named uv`**  
  Cause: Different Python interpreters (for example, `py` using 3.12 while `uv` installed in 3.11).  
  Fix: Use a consistent interpreter version (for example, `py -3.11 -m ...`) or call tools directly from `.venv\Scripts`.

- **`password authentication failed for user "root"`**  
  Cause: Existing initialized data or password mismatch in client flow.  
  Fix: Run `ALTER USER ... WITH PASSWORD ...` and verify with TCP auth command above.
