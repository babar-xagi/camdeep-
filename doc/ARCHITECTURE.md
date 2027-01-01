# 🏗️ Architecture

CAMDEEP is a split application: a SvelteKit website, a Django-Bolt JSON API, Django admin, and a relational database.

![CAMDEEP architecture diagram](images/architecture.svg)

## 🧩 System map

```mermaid
flowchart LR
    Visitor[👤 Visitor / student] --> UI[🖥️ SvelteKit UI :5173]
    Staff[🧭 Staff] --> Admin[Django admin /admin]
    UI -->|JSON + JWT| API[⚡ Django-Bolt :8000/api]
    Admin --> ORM[Django ORM]
    API --> ORM
    ORM --> DB[(🗃️ SQLite or PostgreSQL)]
    API --> Media[🖼️ /media files]
    UI -->|img src| Media
```

## 🔄 Request flow

```mermaid
sequenceDiagram
    participant Browser
    participant Svelte as SvelteKit
    participant Bolt as Django-Bolt
    participant DB as Database

    Browser->>Svelte: Open /skills
    Svelte->>Bolt: GET /api/skills
    Bolt->>DB: Read active skills
    DB-->>Bolt: Skill rows
    Bolt-->>Svelte: JSON list
    Svelte-->>Browser: Render skill cards
```

Login uses the same path, then stores a JWT:

```mermaid
sequenceDiagram
    participant Browser
    participant Svelte as SvelteKit
    participant Bolt as Django-Bolt

    Browser->>Svelte: Submit login form
    Svelte->>Bolt: POST /api/auth/login
    Bolt-->>Svelte: access_token + user
    Svelte->>Svelte: Save token in localStorage
    Svelte->>Bolt: GET /api/me/dashboard with Bearer token
    Bolt-->>Svelte: Student record, enrollments, certificates
```

## 🖥️ Frontend

| Piece | Choice | Role |
| --- | --- | --- |
| Framework | SvelteKit 3 | File-based routes in `frontend/src/routes` |
| UI language | Svelte 5 runes | `$state`, `$props`, event handlers |
| Styling | Tailwind CSS 4 | Design tokens in `frontend/src/app.css` |
| Rendering | `ssr = false` | Pages fetch the API in the browser |
| API helper | `frontend/src/lib/api.ts` | `apiGet`, `apiSend`, media URLs |
| Auth helper | `frontend/src/lib/auth.ts` | Login, register, token storage |

The website does not talk to the database. Every catalog page calls `http://127.0.0.1:8000/api/...`.

### Route map

| URL | Page |
| --- | --- |
| `/` | Homepage |
| `/about` | Vision, mission, founder |
| `/skills` and `/skills/[slug]` | Skill catalog and detail |
| `/programs` and `/programs/[slug]` | Program catalog and detail |
| `/schools` and `/schools/[slug]` | Partner schools |
| `/resources` and `/resources/[slug]` | Learning resources |
| `/blog` and `/blog/[slug]` | Blog |
| `/faq` | FAQs |
| `/contact` | Contact form |
| `/login` and `/register` | Account access |
| `/profile` | Logged-in dashboard |
| `/certificates` | Public certificate check |

## ⚡ Backend

Django-Bolt runs the HTTP server with `python manage.py runbolt --dev`.

| File | Responsibility |
| --- | --- |
| `config/settings.py` | Apps, CORS, media, `BOLT_API` |
| `config/api.py` | Collects routers under `/api` |
| `config/urls.py` | Django admin URLconf |
| `*/api.py` | JSON endpoints for each domain |
| `config/media.py` | Safe media URLs and plain strings |

Bolt also serves:

- `/docs` OpenAPI UI
- `/admin/` Django admin through an ASGI mount
- `/media/` uploaded images
- `/static/` admin assets

`BoltAPI` itself is created with no prefix. Each router is included with `prefix="/api"`. That keeps admin at `/admin/` instead of `/api/admin/`.

## 🔐 Authentication

```mermaid
flowchart TD
    Register[POST /api/auth/register] --> JWT[JWT access token]
    Login[POST /api/auth/login] --> JWT
    JWT --> Store[Browser localStorage]
    Store --> Header[Authorization: Bearer token]
    Header --> Me[GET /api/auth/me]
    Header --> Dash[GET /api/me/dashboard]
```

- Public pages need no token.
- Profile and dashboard require `JWTAuthentication` and `IsAuthenticated`.
- The website sends the token on every API call when one is stored.
- CORS allows the Svelte origins on ports 5173 and 4173.

## 🗃️ Data

The database holds the education domain:

```mermaid
erDiagram
    CustomUser ||--o| Student : has
    CustomUser ||--o| Trainer : has
    School ||--o{ Student : enrolls
    School ||--o{ SchoolProgram : offers
    Program ||--o{ SchoolProgram : scheduled
    Skill ||--o{ Program : shapes
    Program ||--o{ ProgramProject : contains
    Student ||--o{ StudentProgramEnrollment : takes
    Student ||--o{ Certificate : receives
    BlogPost }o--|| CustomUser : authored_by
```

See [DATA_MODEL.md](DATA_MODEL.md) for the full model list.

## 🧭 Admin versus website

| Task | Website | Admin |
| --- | --- | --- |
| Browse skills, programs, schools | Yes | Yes |
| Send a contact message | Yes | Review messages |
| Log in as a student | Yes | Optional |
| Create a school or sign an MOU | No | Yes |
| Publish a blog post | No | Yes |
| Issue a certificate | No | Yes |

## 📦 Runtime picture

```text
frontend/          SvelteKit app
config/            Django settings and Bolt API root
accounts/          Users and JWT auth endpoints
core/              Homepage, FAQs, contact
skills/            Seven CAMDEEP skills
programs/          Programs, projects, modules
schools/           Partner schools
students/          Student dashboard API
certificates/      Public certificate verification
resources/         Downloadable or linked resources
cms/               Blog posts
media/             Uploaded images
```

## 🛡️ Local security notes

- Demo passwords are for local seed data only.
- Change `SECRET_KEY` before any shared deployment.
- JWTs live in `localStorage`, so the site should be served over HTTPS outside local development.
- Public school pages hide pending or unsigned partnerships.
