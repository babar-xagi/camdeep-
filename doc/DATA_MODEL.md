# 🗃️ Data model

CAMDEEP keeps the education domain in Django models. The website never writes these tables directly. Staff edit them in admin, and the API reads the public subset.

## 🧭 App map

| App | Main models | Used by |
| --- | --- | --- |
| `accounts` | `CustomUser`, `UserRole`, `AuditLog` | Login, roles, admin |
| `core` | `SiteSetting`, `HomePage`, `Feature`, `FAQ` | Homepage and FAQ |
| `skills` | `Skill`, `SkillLevel`, `SkillArea` | Skill catalog |
| `programs` | `Program`, `ProgramProject`, `ProgramModule` | Program catalog |
| `schools` | `School`, `SchoolProgram` | Partner schools |
| `students` | `Student`, `StudentProgramEnrollment`, `StudentSkillProgress` | Profile dashboard |
| `trainers` | `Trainer`, `TrainerAssignment`, `TrainerFeedback` | School detail |
| `assessments` | `Assessment`, `StudentAssessmentResult` | Admin assessment records |
| `certificates` | `CertificateTemplate`, `Certificate` | Public verification |
| `resources` | `ResourceCategory`, `Resource` | Resource library |
| `cms` | `Page`, `BlogPost`, `Testimonial`, `ContactMessage` | Blog, homepage quotes, contact |
| `partnerships` | `MOU`, `Partnership` | School partnership records |

## 🔗 Core relationships

```mermaid
erDiagram
    CustomUser ||--o| Student : student_profile
    CustomUser ||--o| Trainer : trainer_profile
    School ||--o{ Student : has
    School ||--o{ SchoolProgram : runs
    Program }o--|| Skill : belongs_to
    Program ||--o{ ProgramProject : includes
    ProgramProject ||--o{ ProgramModule : includes
    Student ||--o{ StudentProgramEnrollment : enrolled
    StudentProgramEnrollment ||--o{ StudentSkillProgress : tracks
    Student ||--o{ Certificate : awarded
    Trainer ||--o{ TrainerAssignment : visits
    School ||--o{ TrainerAssignment : hosts
```

## 👤 Users and roles

`CustomUser` extends Django's user with role, phone, bio, and address fields.

| Role | Typical use |
| --- | --- |
| `admin` | Staff administrator |
| `trainer` | Classroom trainer |
| `school_admin` | School coordinator |
| `student` | Learner |
| `parent` | Guardian |

Public registration cannot create an `admin` account.

## 🧠 Skills

Each skill has:

- A stable slug such as `creativity`
- An emoji icon
- Learning outcomes stored as one line per outcome
- Four proficiency levels: beginner, intermediate, advanced, expert
- Practice areas such as idea generation

## 📘 Programs

A program belongs to one skill and one target grade. Seed data creates Grade 8 programs such as `creativity-grade-8`.

Each program has two projects. Each project has modules such as kickoff workshop and studio week.

## 🏫 Schools

Public school pages require both:

- `status = active`
- `mou_signed = True`

`SchoolProgram` links a school to a program for a grade and stores the student count.

## 🎓 Students

A `Student` links one user to one school. The dashboard reads:

- Roll number, grade, school
- Program enrollments and progress percentage
- Issued certificates

## 🧑‍🏫 Trainers

A trainer is linked to a user. Assignments connect the trainer to a school and program. School detail pages list trainers attached to that school.

## ✅ Certificates

A certificate has a UUID `certificate_id`. Public verification looks up that UUID and treats `status="issued"` as valid.

## 📰 Content

| Model | Public rule |
| --- | --- |
| `HomePage` | Published homepage copy |
| `Feature` | Active homepage features |
| `FAQ` | Active questions |
| `BlogPost` | `status="published"` |
| `Testimonial` | Featured and approved |
| `ContactMessage` | Created by the contact form |
| `Resource` | `status="published"` |

## 🌱 Demo records

`python manage.py seed_demo` creates:

- Admin, trainer, and student users
- Three Lahore partner schools
- Seven Grade 8 programs
- One student enrollment at 45% progress
- One issued Creativity certificate
- Blog posts with generated banner images
