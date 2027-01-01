# 🛠️ Developer guide

This guide is for people changing CAMDEEP code.

![Architecture](images/architecture.svg)

## 🧰 Tools and technologies

### Backend

| Tool | Version | Use |
| --- | --- | --- |
| Python | 3.12 | Runtime |
| Django | 6.0.4 | Models, admin, auth, migrations |
| django-bolt | 0.14.1 | Rust/Actix JSON API, JWT, CORS, OpenAPI |
| python-decouple | 3.8 | Environment settings |
| django-taggit | 6.1.0 | Skill tags |
| dj-database-url | 2.1.0 | `DATABASE_URL` parsing |
| Pillow | 10+ | Seed images and media |
| pytest + pytest-django | current | API tests |

### Frontend

| Tool | Version | Use |
| --- | --- | --- |
| SvelteKit | 3.5 | App framework |
| Svelte | 5.63 | Components and runes |
| Vite | 8.4 | Dev server and build |
| Tailwind CSS | 4.3 | Styling |
| TypeScript | 6.0 | Types |
| svelte-check | 4.8 | Template and type checks |

### Local services

| Service | Command | Port |
| --- | --- | --- |
| API, docs, admin | `python manage.py runbolt --dev` | 8000 |
| Website | `npm run dev -- --host 127.0.0.1 --port 5173` | 5173 |

## 📁 Repository layout

```text
camdeep-/
├── accounts/            users, roles, auth API
├── assessments/         assessment models and admin
├── certificates/        certificate models and verify API
├── cms/                 blog, pages, testimonials, contact messages
├── config/              settings, Bolt API root, media helpers
├── core/                homepage, features, FAQs, contact API
├── doc/                 current documentation and screenshots
├── frontend/            SvelteKit website
├── partnerships/        MOU and partnership models
├── programs/            programs, projects, modules
├── resources/           resource library API
├── schools/             partner schools API
├── skills/              seven skills and seed commands
├── students/            student records and dashboard API
├── tests/               API tests
├── trainers/            trainer models and admin
├── manage.py
├── requirements.txt
└── README.md
```

## 🧠 How a feature usually moves

```mermaid
flowchart LR
    Model[Django model] --> Admin[Admin registration]
    Model --> API[Bolt router]
    API --> Test[pytest]
    API --> UI[Svelte page]
```

1. Add or change a Django model and migration.
2. Register it in admin if staff need to edit it.
3. Expose a JSON shape in the matching `api.py`.
4. Cover the endpoint in `tests/test_api.py`.
5. Render it in a Svelte route.

## ⚡ Backend conventions

- Handlers are `async`.
- Use async ORM helpers such as `afirst()`, `aexists()`, `asave()`, and `async for`.
- Convert lazy Django strings with `str()` or `plain()` before returning JSON.
- Keep public school queries limited to `status="active"` and `mou_signed=True`.
- Put shared media URL logic in `config/media.py`.
- Include routers from `config/api.py` with `prefix="/api"`.

Example public handler:

```python
@router.get("")
async def list_skills() -> list[dict]:
    skills = []
    async for skill in Skill.objects.filter(is_active=True).order_by("order"):
        skills.append(skill_card(skill))
    return skills
```

## 🖥️ Frontend conventions

- Routes live in `frontend/src/routes`.
- Shared fetch helpers live in `frontend/src/lib`.
- Import local modules with `#lib/...`, not `$lib/...`.
- Keep `ssr = false` in `+layout.ts` because pages read `localStorage` and call the API from the browser.
- Use the shared CSS classes in `app.css`: `page`, `card`, `btn`, `field`, `eyebrow`.

## 🔐 Auth flow for developers

1. `POST /api/auth/login` returns `access_token` and `user`.
2. The frontend stores `camdeep_token` and `camdeep_user`.
3. Later requests send `Authorization: Bearer <token>`.
4. Protected handlers declare `auth=[JWTAuthentication()]` and `guards=[IsAuthenticated()]`.

## 🧪 Testing

```bash
pytest -q
```

`tests/test_api.py` seeds demo data, then checks health, catalogs, detail pages, login, dashboard, register, and contact.

Frontend checks:

```bash
cd frontend
npm run check
npm run build
```

## 🌱 Seed data

| Command | Result |
| --- | --- |
| `python manage.py load_initial_data` | Seven skills and site settings |
| `python manage.py seed_demo` | Full demo school, student, content, and certificate |

`seed_demo` is safe to re-run. It updates demo users and refreshes blog images.

## 🧭 Adding a new public page

1. Add a Bolt route if the page needs new data.
2. Create `frontend/src/routes/<name>/+page.svelte`.
3. Fetch with `apiGet` inside `onMount`.
4. Add a nav or footer link in `+layout.svelte` if users should find it.
5. Capture a screenshot and update `doc/USER_GUIDE.md`.

## 🧯 Developer troubleshooting

| Problem | Check |
| --- | --- |
| `SynchronousOnlyOperation` | A handler used sync ORM in async code |
| JSON error about a lazy proxy | A `get_*_display()` value was not converted with `str()` |
| `#lib` import fails in svelte-check | `frontend/tsconfig.json` paths for `#lib` |
| Admin mounted under `/api/admin` | `BoltAPI` was given a prefix; keep the root API unprefixed |
| Frontend cannot import `src/lib` | Root `.gitignore` must not ignore `frontend/src/lib` |

## 📚 Related docs

- [Setup](SETUP.md)
- [Architecture](ARCHITECTURE.md)
- [API reference](API_REFERENCE.md)
- [Data model](DATA_MODEL.md)
- [Admin guide](ADMIN_GUIDE.md)
