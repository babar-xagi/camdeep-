# ⚙️ Setup guide

This guide gets CAMDEEP running on a local machine.

## ✅ Requirements

| Tool | Version used in this project | Why it is needed |
| --- | --- | --- |
| Python | 3.12 | Django, Django-Bolt, seed commands, tests |
| Node.js | 24 | SvelteKit frontend |
| npm | 10 | Install frontend packages |
| SQLite | bundled with Python | Default local database |

Optional later: PostgreSQL through `DATABASE_URL`.

## 📦 1. Clone and enter the repo

```bash
git clone https://github.com/babar-xagi/camdeep-.git
cd camdeep-
```

## 🐍 2. Create the Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## 🧱 3. Prepare the database and demo content

```bash
python manage.py migrate
python manage.py seed_demo
```

`seed_demo` loads the seven skills, FAQs, programs, three partner schools, a trainer, a student, resources, blog posts, testimonials, and one issued certificate.

## ⚡ 4. Start the API

```bash
python manage.py runbolt --dev
```

| Check | URL |
| --- | --- |
| Health | http://127.0.0.1:8000/api/health |
| OpenAPI docs | http://127.0.0.1:8000/docs |
| Admin | http://127.0.0.1:8000/admin/ |

![API docs](images/api-docs.png)

## 🖥️ 5. Start the website

In a second terminal:

```bash
cd frontend
npm install
npm run dev -- --host 127.0.0.1 --port 5173
```

Open http://127.0.0.1:5173

![Homepage](images/home.png)

## 🔐 Demo accounts

| Role | Username | Password | Where to use it |
| --- | --- | --- | --- |
| Admin | `admin` | `CamdeepAdmin123!` | Django admin |
| Student | `student` | `CamdeepStudent123!` | Website login and profile |
| Trainer | `trainer` | `CamdeepTrainer123!` | Website login |

These passwords are for local demo data only.

## 🌍 Environment variables

Copy `.env.example` to `.env` when you need custom settings.

| Variable | Default | Purpose |
| --- | --- | --- |
| `DEBUG` | `True` | Local development mode |
| `SECRET_KEY` | insecure dev key | Django signing key |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` | Hosts Bolt will accept |
| `CORS_ALLOWED_ORIGINS` | localhost 5173 and 4173 | Lets the Svelte app call the API |
| `DATABASE_URL` | `sqlite:///db.sqlite3` | SQLite by default. A value starting with `postgresql://` switches to PostgreSQL |
| `PUBLIC_API_URL` | `http://127.0.0.1:8000/api` | Frontend API base URL. Set this in the Svelte environment if the API host changes |

## 🧪 6. Run checks

```bash
pytest -q
cd frontend
npm run check
npm run build
```

## 🧯 Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Website says it cannot load data | API is not running | Start `python manage.py runbolt --dev` |
| Browser CORS error | Frontend origin is not allowed | Add the origin to `CORS_ALLOWED_ORIGINS` |
| Empty catalog | Demo data was not seeded | Run `python manage.py seed_demo` |
| Admin returns 404 | API was started with an old process | Restart `runbolt` after pulling latest code |
| Images missing | Media files were not generated | Re-run `seed_demo` and confirm `/media/` loads |
| Login works but profile is empty | Account has no student record | Use the seeded `student` user or create a Student in admin |

## 📁 Useful commands

```bash
python manage.py load_initial_data   # seven skills and site settings
python manage.py seed_demo           # full demo dataset
python manage.py createsuperuser     # extra admin user
python manage.py runbolt --dev       # API + admin
```
