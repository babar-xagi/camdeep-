# 🌟 CAMDEEP
### A Real-World Educational Framework with Global Competencies

CAMDEEP is a Grades 6–10 life-skills platform. Schools teach seven skills through monthly chapters, classroom projects, and trainer visits. The current app is a **SvelteKit website**, a **Django-Bolt JSON API**, and **Django admin** for staff operations.

![CAMDEEP homepage](doc/images/home.png)

<p align="center">
  <img src="doc/images/home-mobile.png" alt="CAMDEEP homepage on mobile" width="280" />
</p>

## 📚 Documentation

Detailed guides live in [`doc/`](doc/README.md):

| Guide | What it covers |
| --- | --- |
| [👤 User guide](doc/USER_GUIDE.md) | Browse the site, register, view a profile, verify a certificate |
| [🛠️ Developer guide](doc/DEVELOPER_GUIDE.md) | Tools, repo layout, conventions, and tests |
| [🏗️ Architecture](doc/ARCHITECTURE.md) | How the UI, API, admin, and database work together |
| [🔌 API reference](doc/API_REFERENCE.md) | Every public and authenticated endpoint |
| [⚙️ Setup](doc/SETUP.md) | Install, seed, run, and troubleshoot |
| [🗃️ Data model](doc/DATA_MODEL.md) | Django apps, models, and relationships |
| [🧭 Admin guide](doc/ADMIN_GUIDE.md) | Manage schools, content, and certificates |

## 🏗️ Architecture

![CAMDEEP architecture](doc/images/architecture.svg)

```mermaid
flowchart LR
    Visitor[Visitor / student] --> UI[SvelteKit UI :5173]
    Staff[Staff] --> Admin[Django admin /admin]
    UI -->|JSON + JWT| API[Django-Bolt API :8000]
    Admin --> DB[(SQLite or PostgreSQL)]
    API --> DB
```

1. The browser loads the SvelteKit site on port 5173.
2. Pages call `http://127.0.0.1:8000/api` for JSON.
3. Login returns a JWT. The website stores it and sends `Authorization: Bearer ...` for profile requests.
4. Staff edit schools, programs, blog posts, and certificates in Django admin.
5. Django models persist in SQLite locally, or PostgreSQL when `DATABASE_URL` starts with `postgresql://`.

## 🧰 Tools and technologies

| Layer | Tools |
| --- | --- |
| Frontend | SvelteKit 3, Svelte 5, Tailwind CSS 4, Vite, TypeScript |
| API | Django 6.0.4, django-bolt 0.14.1, JWT, CORS, OpenAPI `/docs` |
| Admin | Django admin at `/admin/` |
| Data | SQLite by default, optional PostgreSQL, Pillow media files |
| Tests | pytest, pytest-django, svelte-check |

## 🖼️ UI screenshots

| Skills | Programs |
| --- | --- |
| ![Skills](doc/images/skills.png) | ![Programs](doc/images/programs.png) |

| Partner schools | Student profile |
| --- | --- |
| ![Schools](doc/images/schools.png) | ![Profile](doc/images/profile.png) |

| Login | Certificate check |
| --- | --- |
| ![Login](doc/images/login.png) | ![Certificates](doc/images/certificates.png) |

| API docs | Django admin |
| --- | --- |
| ![API docs](doc/images/api-docs.png) | ![Admin](doc/images/admin-home.png) |

More screens, including skill detail, blog, FAQ, contact, and the mobile menu, are in [`doc/images/`](doc/images/) and the [user guide](doc/USER_GUIDE.md).

## 🚀 Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runbolt --dev
```

In a second terminal:

```bash
cd frontend
npm install
npm run dev -- --host 127.0.0.1 --port 5173
```

| Service | URL |
| --- | --- |
| Public site | http://127.0.0.1:5173 |
| API | http://127.0.0.1:8000/api |
| API docs | http://127.0.0.1:8000/docs |
| Django admin | http://127.0.0.1:8000/admin/ |

Demo accounts created by `seed_demo`:

| Role | Username | Password |
| --- | --- | --- |
| Admin | `admin` | `CamdeepAdmin123!` |
| Student | `student` | `CamdeepStudent123!` |
| Trainer | `trainer` | `CamdeepTrainer123!` |

The frontend reads `PUBLIC_API_URL` and defaults to `http://127.0.0.1:8000/api`.

Demo certificate ID for local verification:

```text
014cd3a1-3f53-4482-b501-7ec0fd62981b
```

Full install notes are in [doc/SETUP.md](doc/SETUP.md).

---

## 📖 About the Project

**CAMDEEP** stands for a transformative approach to education that focuses on developing students' cognitive, practical, and ethical abilities. The project introduces structured training programs, interactive activities, and project-based learning for students from Grade 6 to Grade 10.

The initiative aims to nurture creativity, analytical thinking, and problem-solving skills, preparing students for both academic success and professional excellence.

---

## 🎯 Vision

To empower students with real-world skills that foster innovation, critical thinking, and global competitiveness.

---

## 🚀 Mission

To transform traditional education by integrating practical life skills into classrooms through structured modules, interactive learning, and experiential activities.

---

## 🧠 Core Skills (7 Pillars of CAMDEEP)

1. **Creativity**
2. **Analytical Thinking**
3. **Management Skills**
4. **Digital Skills**
5. **Entrepreneurship**
6. **Ethics**
7. **Problem Solving**

Each skill is designed to prepare students for real-life challenges and future career opportunities.

---

## 📚 Program Structure

| Component | Details |
| --- | --- |
| Target Audience | Students of Grades 6–10 |
| Chapters | 7 Skills-Based Chapters |
| Activities per Chapter | 2 Projects |
| Duration per Project | 15 Days |
| Duration per Chapter | 1 Month |
| Teaching Method | Project-Based Learning |
| Assessment | Worksheets and Practical Evaluation |
| Trainer Visits | Twice a Month |

---

## 🏫 School Collaboration

CAMDEEP collaborates with schools through a formal **Memorandum of Understanding (MOU)**. The partnership ensures the structured implementation of life skills education.

### MOU Deliverables
- CAMDEEP Training Modules
- Student Worksheets and Assessments
- Teacher Guidance and Feedback
- Certification and Evaluation

A school appears on the public site only when its partnership is active and the MOU is signed.

---

## 📦 Branding & Documentation

To maintain a professional identity, CAMDEEP includes:

- Branded MOU Files
- Legal Envelope Stickers
- Official Logo and Tagline
- Institutional Documentation

**Official Tagline:**
> *A Real-World Educational Framework with Global Competencies*

---

## 🎨 Designed Resources

- 📘 Skill-Based Curriculum Books
- 📝 Student Worksheets
- 📊 Assessment Frameworks
- 🏷️ MOU Envelope Stickers
- 📁 Institutional Partnership Files

---

## 💼 Career Readiness Impact

CAMDEEP prepares students for the modern job market by developing:

- Critical Thinking
- Communication Skills
- Leadership and Responsibility
- Digital Literacy
- Entrepreneurial Mindset
- Ethical Decision-Making
- Time and Task Management

---

## 📊 CAMDEEP vs Traditional Education

| Feature | Traditional Education | CAMDEEP |
| --- | --- | --- |
| Focus | Exams & Memorization | Skills & Practical Learning |
| Learning Style | Theory-Based | Project-Based |
| Student Role | Passive | Active |
| Outcome | Academic Knowledge | Career Readiness |
| Assessment | Written Exams | Real-Life Activities |

---

## 👨‍🏫 Founder

**M. Umair Ahmad**  
Founder & Project Director, CAMDEEP

📍 Purana Kahna, Near Superior College,  
Main Ferozepur Road, Lahore, Pakistan  
📞 +92 316 8494258 | +92 305 6256623

---

## 🤝 Partnerships

CAMDEEP is currently collaborating with multiple schools to integrate life skills into mainstream education through structured training programs and MOUs.

---

## 📌 Future Goals

- Expand to national and international institutions
- Develop digital learning platforms
- Introduce teacher training programs
- Launch certification and accreditation systems
- Publish CAMDEEP curriculum books
- Integrate AI-powered educational tools

---

## 📄 License

This project is released under the [MIT License](LICENSE).

---

## 🌐 Connect With Us

For collaborations, partnerships, or inquiries, please contact:

📧 Email: info@camdeep.edu  
📞 Phone: +92 316 8494258  
📍 Lahore, Pakistan

---

### ⭐ Empowering Minds. Transforming Futures.
**CAMDEEP – Building Skills for a Better Tomorrow.**
