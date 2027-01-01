# 🌟 CAMDEEP Project
### A Real-World Educational Framework with Global Competencies

CAMDEEP is an innovative educational initiative designed to equip students with essential 21st-century life skills. It bridges the gap between traditional academic learning and real-world practical competencies, preparing students for future careers, entrepreneurship, and responsible citizenship.

The current application is a Django-Bolt JSON API with a SvelteKit frontend. Django admin remains available for content and school operations.

## Run locally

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

- Public site: http://127.0.0.1:5173
- API docs: http://127.0.0.1:8000/docs
- Django admin: http://127.0.0.1:8000/admin/

Demo accounts created by `seed_demo`:

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | CamdeepAdmin123! |
| Student | student | CamdeepStudent123! |
| Trainer | trainer | CamdeepTrainer123! |

The frontend reads `PUBLIC_API_URL` and defaults to `http://127.0.0.1:8000/api`.

---

## 📖 About the Project

**CAMDEEP** stands for a transformative approach to education that focuses on developing students' cognitive, practical, and ethical abilities. The project introduces structured training programs, interactive activities, and project-based learning for students from Grade 6 to Grade 10.

The initiative aims to nurture creativity, analytical thinking, and problem-solving skills—ensuring that students are prepared for both academic success and professional excellence.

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
|----------|---------|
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
|---------|----------------------|---------|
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

This project is proprietary and intended for educational and institutional collaboration. Unauthorized use or reproduction without permission is prohibited.

---

## 🌐 Connect With Us

For collaborations, partnerships, or inquiries, please contact:

📧 Email: camdeep.official@gmail.com *(Add your official email)*  
📞 Phone: +92 316 8494258  
📍 Lahore, Pakistan

---

### ⭐ Empowering Minds. Transforming Futures.
**CAMDEEP – Building Skills for a Better Tomorrow.**