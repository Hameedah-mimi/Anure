# Anure Cultures Fashion and Style

Luxury bespoke fashion & tailoring website — Django + HTML/CSS/JS.

**Address:** 211 Windermere Road, Middleton, Manchester, M24 5PX  
**Phone:** +44 7472325231  
**Email:** nurudeena310@gmail.com

## Quick start

```bash
cd anure_cultures
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env   # or: cp .env.example .env

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/  
Admin: http://127.0.0.1:8000/admin/ (view Contact inquiries)

## Email (production)

Set in `.env`:

- `EMAIL_HOST_USER` / `EMAIL_HOST_PASSWORD` (Gmail app password recommended)
- `EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend`
- `CONTACT_NOTIFY_EMAIL=nurudeena310@gmail.com`

In development, emails print to the console.

## Phase 2

Add a `shop` app under the same project for e-commerce without restructuring the brand site.
