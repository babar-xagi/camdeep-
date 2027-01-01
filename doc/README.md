# 📚 CAMDEEP documentation

Welcome to the CAMDEEP docs. This folder explains the product for visitors, school users, and developers.

![CAMDEEP homepage](images/home.png)

## 🗺️ Start here

| Guide | Who it is for | What you will learn |
| --- | --- | --- |
| [👤 User guide](USER_GUIDE.md) | Students, parents, schools, visitors | How to browse the site, create an account, view a profile, and verify a certificate |
| [🛠️ Developer guide](DEVELOPER_GUIDE.md) | Engineers | Repo layout, tools, local workflow, testing, and coding conventions |
| [🏗️ Architecture](ARCHITECTURE.md) | Engineers and reviewers | How the UI, API, admin, and database work together |
| [🔌 API reference](API_REFERENCE.md) | Frontend and integration work | Every public and authenticated endpoint |
| [⚙️ Setup](SETUP.md) | Anyone running the app | Install, seed, run, and troubleshoot |
| [🗃️ Data model](DATA_MODEL.md) | Developers and admins | Django apps, models, and how records connect |
| [🧭 Admin guide](ADMIN_GUIDE.md) | Staff | How to manage content, schools, and certificates in Django admin |

## ✨ What CAMDEEP is

CAMDEEP is a Grades 6–10 life-skills platform. Schools teach seven skills through monthly chapters, classroom projects, and trainer visits. The current software has three faces:

1. 🖥️ **SvelteKit website** for the public catalog, contact form, login, profile, and certificate checks
2. ⚡ **Django-Bolt API** that serves JSON to the website
3. 🧭 **Django admin** for staff who manage schools, programs, content, and certificates

## 🖼️ UI gallery

| Screen | Preview |
| --- | --- |
| Homepage | ![Homepage](images/home.png) |
| About | ![About](images/about.png) |
| Skills | ![Skills](images/skills.png) |
| Programs | ![Programs](images/programs.png) |
| Schools | ![Schools](images/schools.png) |
| Student profile | ![Profile](images/profile.png) |
| Certificate check | ![Certificates](images/certificates.png) |
| Mobile homepage | ![Mobile homepage](images/home-mobile.png) |

## 🔗 Live local URLs

| Service | URL |
| --- | --- |
| Website | http://127.0.0.1:5173 |
| API | http://127.0.0.1:8000/api |
| API docs | http://127.0.0.1:8000/docs |
| Admin | http://127.0.0.1:8000/admin/ |

## 📌 Note on older root docs

Files such as `SETUP.md`, `STARTUP_CHECKLIST.md`, and `SCHOOL_MANAGEMENT_GUIDE.md` in the repository root describe the earlier Django-template app. Use this `doc/` folder for the current SvelteKit + Django-Bolt system.
