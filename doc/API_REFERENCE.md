# 🔌 API reference

Base URL: `http://127.0.0.1:8000/api`

Interactive docs: http://127.0.0.1:8000/docs

![OpenAPI docs](images/api-docs.png)

Send JSON. Authenticated routes need:

```http
Authorization: Bearer <access_token>
```

## ❤️ System

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/health` | No | Returns `{ "status": "ok", "service": "camdeep" }` |

## 🏠 Core

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/site` | No | Site name, contact details, social links |
| GET | `/api/home` | No | Hero, features, skills, testimonials, posts, stats |
| GET | `/api/faqs` | No | Active FAQs |
| POST | `/api/contact` | No | Store a contact message |

Contact body:

```json
{
  "name": "Parent",
  "email": "parent@example.com",
  "subject": "Partnership",
  "message": "We want to learn more about CAMDEEP."
}
```

## 🔐 Auth

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| POST | `/api/auth/register` | No | Create a public account and return a JWT |
| POST | `/api/auth/login` | No | Log in and return a JWT |
| GET | `/api/auth/me` | Yes | Current user profile |
| PATCH | `/api/auth/me` | Yes | Update profile fields |

Register body:

```json
{
  "username": "newstudent",
  "email": "newstudent@example.com",
  "password": "StrongPass123!",
  "first_name": "New",
  "last_name": "Student",
  "role": "student"
}
```

Allowed public roles: `student`, `parent`, `trainer`, `school_admin`.

Login body:

```json
{
  "username": "student",
  "password": "CamdeepStudent123!"
}
```

Successful login or register returns:

```json
{
  "access_token": "<jwt>",
  "token_type": "Bearer",
  "user": { "username": "student", "role": "student" }
}
```

## 🧠 Skills

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/skills` | No | Active skills |
| GET | `/api/skills/{slug}` | No | Outcomes, levels, areas, related programs |

Example slug: `creativity`.

## 📘 Programs

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/programs` | No | Published programs. Optional `grade` and `skill` filters |
| GET | `/api/programs/{slug}` | No | Outcomes, projects, and modules |

Example slug: `creativity-grade-8`.

## 🏫 Schools

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/schools` | No | Active schools with a signed MOU |
| GET | `/api/schools/{slug}` | No | School detail, programs, trainers |

Example slug: `superior-college-lahore`.

## 📎 Resources

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/resources` | No | Categories and published items. Optional `category` slug |
| GET | `/api/resources/{slug}` | No | Resource detail |
| GET | `/api/resources/{slug}/download` | No | File download when a file exists |

## 📰 Blog

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/blog` | No | Published posts |
| GET | `/api/blog/{slug}` | No | Post body and recent posts |

Opening a post increments `view_count`.

## ✅ Certificates

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/certificates/verify/{certificate_id}` | No | Public certificate check |

`certificate_id` must be a UUID. A valid issued certificate returns student, school, title, and issue date.

## 🎓 Dashboard

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| GET | `/api/me/dashboard` | Yes | Student record, enrollments, certificates |

If the user has no student record, the API still returns the role and empty lists.

## 🚦 Status codes

| Code | Meaning |
| --- | --- |
| 200 | Success |
| 201 | Created, used by register and contact |
| 400 | Invalid password or bad input |
| 401 | Missing or invalid login |
| 404 | Unknown slug, school, or certificate |
| 409 | Username or email already taken |
| 422 | Path value failed validation, such as a bad UUID |

## 🧪 Quick curl checks

```bash
curl http://127.0.0.1:8000/api/health
curl http://127.0.0.1:8000/api/skills
curl -X POST http://127.0.0.1:8000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"username":"student","password":"CamdeepStudent123!"}'
```
