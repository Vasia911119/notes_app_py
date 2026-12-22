# notes_app

## Getting started

1. Create and activate a virtual environment.
2. Install the dependencies: `python -m pip install -r requirements.txt`
3. Apply the migrations: `python manage.py migrate`
4. Load the test data: `python manage.py loaddata notes/test_data`
5. Start the server: `python manage.py runserver`
6. Open http://127.0.0.1:8000/

Expected result in the browser: the main page with a list of test notes.

Loading the test data again overwrites the notes and categories with the same ids.

## PostgreSQL

The app uses SQLite by default. It uses PostgreSQL when `POSTGRES_DB` is set.

1. Create the database (asks for the PostgreSQL password): `createdb -U postgres notes_app`
2. Set the variables in the same PowerShell window where you run Django:

   ```powershell
   $env:POSTGRES_DB = "notes_app"
   $env:POSTGRES_PASSWORD = "<your password>"
   ```

3. Run steps 3-5 from "Getting started".

Optional variables: `POSTGRES_USER` (default `postgres`), `POSTGRES_HOST` (default `localhost`), `POSTGRES_PORT` (default `5432`).
