# SkillsTrade

SkillsTrade is a Django website and REST API for sharing skills and lessons and finding schools and courses. Regular accounts have a profile; school accounts have a school record. Users can browse public listings and manage their own content.

## Deployed site

**Live URL:** _Add the deployed website URL here._

## Features

- Browse and search skills, lessons, schools, and courses.
- Create and manage skills, lessons, schools, and courses through the website or API where available.
- Register and manage accounts, profiles, and profile images.
- Authenticate API requests with JSON Web Tokens (JWT).
- Browse the API schema with Swagger UI or ReDoc.
- Send registration welcome emails in a Celery task using Redis.

## Requirements

- Python 3.12 or newer
- PostgreSQL
- Redis (the registration flow queues a welcome email through Redis)
- SMTP credentials for sending email

## Local setup

1. Create and activate a virtual environment from the project root:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```

   On macOS or Linux, activate it with `source .venv/bin/activate`.

2. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Create a PostgreSQL database. Copy `.env.example` to `.env` and replace its placeholder values. For local development, set `DEBUG=True`, set `ALLOWED_HOSTS=127.0.0.1,localhost`, and configure the database, email, and Redis values.

4. Start Redis. With Docker:

   ```bash
   docker run --name skillstrade-redis -p 6379:6379 -d redis
   ```

5. Apply migrations and start Django:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

   Open <http://127.0.0.1:8000/>. The admin site is at <http://127.0.0.1:8000/admin/>.

## Tests

Run the automated test suite from the project root after starting PostgreSQL and configuring the test database credentials in `.env`:

```bash
python manage.py test tests
```

Tests live under the project-level `tests/` directory, grouped by app (`accounts/`, `common/`, `lessons/`, `schools/`, and `skills/`). Modules are organized by type: `test_models.py`, `test_forms.py`, `test_views.py`, and `test_api.py` for the apps with API endpoints.

### Celery worker

Run the worker in a second terminal from the project root. On Windows, use the virtual environment executable and the `solo` pool:

```powershell
& ".\.venv\Scripts\python.exe" -m celery -A skillsTrade worker --loglevel=INFO --pool=solo
```

On macOS or Linux, after activating the virtual environment:

```bash
celery -A skillsTrade worker --loglevel=INFO
```

The worker discovers `@shared_task` functions in installed apps' `tasks.py` modules. The current account task sends a welcome email after registration. Redis must be available when registration queues that task; the worker must be running to process queued emails.

## Website routes

- `/` - home page
- `/skills/` - skills API; use `/skills/<category>/` or `/skills/detail/<slug>` to browse skills on the website
- `/schools/home/` - browse schools
- `/schools/courses/home/` - browse courses
- `/lessons/home/` - browse lessons
- `/accounts/register/`, `/accounts/login/`, `/accounts/logout/` - account access
- `/admin/` - Django administration

## REST API

API endpoints that require authentication use a JWT access token in the header:

```http
Authorization: Bearer <access-token>
```

Obtain a token with `POST /api/token/` using your username and password. Refresh it with `POST /api/token/refresh/`. Account registration and the school list endpoint are public. Other account, skill, lesson, and course API endpoints require authentication; detail endpoints are scoped to the signed-in user's own account or content.

| Method and path | Purpose | Access |
| --- | --- | --- |
| `POST /accounts/` | Register an account | Public |
| `GET /accounts/` | Get the signed-in account | Authenticated |
| `GET`, `PUT`, `PATCH`, `DELETE /accounts/<id>/` | Read or manage your account | Authenticated; own account only |
| `GET`, `POST /skills/` | List active skills or create a skill | Authenticated |
| `GET`, `PUT`, `PATCH`, `DELETE /skills/<id>/` | Read or manage a skill | Authenticated; own skill only |
| `GET /schools/` | List schools | Public |
| `GET`, `PUT`, `PATCH`, `DELETE /schools/<id>/` | Read or manage a school | Authenticated; own school only |
| `GET`, `POST /schools/courses/` | List courses or create one for your school | Authenticated |
| `GET`, `PUT`, `PATCH`, `DELETE /schools/courses/<id>/` | Read or manage a course | Authenticated; own school's courses only |
| `GET`, `POST /lessons/` | List lessons or create a lesson | Authenticated |
| `GET`, `PUT`, `PATCH`, `DELETE /lessons/<id>/` | Read or manage a lesson | Authenticated; own lesson only |
| `POST /api/token/` | Obtain a JWT pair | Public |
| `POST /api/token/refresh/` | Refresh an access token | Public with a refresh token |
| `POST /api/token/blacklist/` | Blacklist a refresh token to log out of the API | Public with a refresh token |
| `GET /api/schema/` | OpenAPI schema | Public |
| `GET /api/schema/swagger-ui/` | Swagger UI | Public |
| `GET /api/schema/redoc/` | ReDoc | Public |

List endpoints use page-number pagination. Search, ordering, and filtering are available on selected skill, lesson, school, and course endpoints.

## Project layout

- `accounts/` - custom user model, profiles, registration, and account API
- `common/` - shared models, forms, and home page
- `skills/` - skills and skills API
- `lessons/` - lessons and lessons API
- `schools/` - schools, courses, forms, and related API endpoints
- `templates/` - Django templates
- `static/` - static assets
- `skillsTrade/` - project settings, URL configuration, and Celery app
- `tests/` - automated tests grouped by app and test type

## License

MIT. See [LICENSE](LICENSE).
