
# MiniSocial (Django)

A tiny full‑stack social app with profiles, posts & comments, and like/follow.

## Features
- User accounts (signup/login/logout)
- User profiles with bio + avatar
- Create posts with optional images
- Like/unlike posts
- Comment on posts
- Follow/unfollow users
- Personalized feed (you + people you follow)

## Tech
- Backend: Django, SQLite
- Frontend: HTML, CSS, JavaScript (Django templates)
- Static files via `collectstatic` (optional)

## Quickstart

```bash
# 1) Create & activate a virtualenv (Windows examples; adapt for macOS/Linux)
python -m venv .venv
.venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) DB setup
python manage.py makemigrations
python manage.py migrate

# 4) Create an admin (optional)
python manage.py createsuperuser

# 5) Run the server
python manage.py runserver

# Open http://127.0.0.1:8000
```

### Notes
- File uploads (avatars/posts) go to your default MEDIA root if you add it. For simplicity we avoided MEDIA settings here; images will work when using a proper storage or adding MEDIA_* to `settings.py` and URL patterns in `urls.py`.
- For production, set a strong `SECRET_KEY`, `DEBUG=False`, and configure allowed hosts + a proper database.
