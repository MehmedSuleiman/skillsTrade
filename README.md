# SkillsTrade

SkillsTrade is a Django website and REST API for sharing skills and lessons, and discovering schools and courses. Users can create an account, publish skills or lessons, and browse learning opportunities. Users can also manage school and course listings.

## Features

- Browse, search, filter, and order skill listings
- Create, edit, and delete skills through the website and REST API
- Create and manage lesson listings through the website and REST API
- Browse schools and courses, with API endpoints to create and manage listings
- Register accounts and view or update the authenticated account through the API
- Authenticate API requests with JSON Web Tokens (JWT)
- Explore the API schema with Swagger UI or ReDoc
- Upload images for skill badges, lesson logos, school logos, course logos, and profile photos
- Celery worker integration for background jobs using Redis

## Requirements

- Python 3.12 or newer
- PostgreSQL
- Redis for running Celery workers

Install the Python packages from `requirements.txt`.

## Run locally

1. Clone the repository and enter the project folder.
2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```


4. Create a PostgreSQL database and copy `.env.example` to `.env`. Set the database values, a secret key, and allowed hosts. Use `DEBUG=True` for local development. Redis settings can stay at their defaults if Redis is running locally on port `6379`.
5. Apply database migrations and start the development server:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

Open <http://127.0.0.1:8000/> in your browser. The admin site is at <http://127.0.0.1:8000/admin/>.

### API endpoints

The API endpoints require a JWT unless otherwise noted. Obtain a token pair from `POST /api/token/`, then send the access token as `Authorization: Bearer <access-token>`. Refresh it with `POST /api/token/refresh/`.

- `GET /accounts/` — list the authenticated account only
- `POST /accounts/` — register an account (public)
- `GET`, `PUT`, `PATCH`, or `DELETE /accounts/<id>/` — retrieve or manage your own account
- `GET` and `POST /skills/`; `GET`, `PUT`, `PATCH`, and `DELETE /skills/<id>/` — list/create skills and manage your own skills
- `GET /schools/` — list verified schools and your own school record; `PUT`, `PATCH`, or `DELETE /schools/<id>/` — manage your own school. School accounts receive a school record at registration.
- `GET` and `POST /schools/courses/`; `GET`, `PUT`, `PATCH`, and `DELETE /schools/courses/<id>/` — list and manage courses belonging to a verified school
- `GET /lessons/home/` — browse lessons on the website
- `GET` and `POST /lessons/`; `GET`, `PUT`, `PATCH`, and `DELETE /lessons/<id>/` — use the lessons API
- `GET /api/schema/swagger-ui/` — interactive API documentation
- `GET /api/schema/redoc/` — ReDoc API documentation
- `GET /api/schema/` — OpenAPI schema

List endpoints support pagination. Where configured, use `?search=...` for text search, `?ordering=...` for ordering, and model field names for filtering.

## Run Celery locally

Celery uses Redis as its message broker and result backend. Start a local Redis server, for example with Docker:

```bash
docker run --name skillstrade-redis -p 6379:6379 -d redis
```

Ensure `CELERY_BROKER_URL` and `CELERY_RESULT_BACKEND` in `.env` point to that Redis server. In a separate terminal, start a worker from the project root:

```powershell
& ".\.venv\Scripts\python.exe" -m celery -A skillsTrade worker --loglevel=INFO --pool=solo
```

The `solo` pool is suitable for local Windows development. Celery autodiscovers task functions in each installed app's `tasks.py` module when they use `@shared_task`. Add tasks to those modules for the worker to process.


## Project layout

- `accounts/` — user accounts, profiles, registration, and account API
- `common/` — shared models, forms, and home page
- `skills/` — skill listings and skills API
- `lessons/` — lesson listings and lessons API
- `schools/` — schools, courses, and related API endpoints
- `templates/` — HTML templates
- `static/` — CSS and other static files
- `skillsTrade/` — Django project settings, URL configuration, and Celery app

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
