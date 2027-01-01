# 🧭 Admin guide

Django admin is the staff console for CAMDEEP. The public website reads the records you publish here.

## 🔑 Open admin

1. Start the API with `python manage.py runbolt --dev`
2. Open http://127.0.0.1:8000/admin/
3. Log in with a staff account

Demo admin:

- Username: `admin`
- Password: `CamdeepAdmin123!`

![Admin login](images/admin-login.png)

![Admin home](images/admin-home.png)

## 🗂️ What each section is for

| Admin section | Use it to |
| --- | --- |
| Accounts | Create users, set roles, review audit logs |
| Core | Edit site settings, homepage copy, features, FAQs |
| Skills | Maintain the seven skills, levels, and practice areas |
| Programs | Publish programs, projects, and modules |
| Schools | Add schools, mark MOUs signed, attach programs |
| Students | Create student records, enrollments, and skill progress |
| Trainers | Add trainers, assignments, and feedback |
| Assessments | Record assessments and student results |
| Certificates | Manage templates and issue or revoke certificates |
| Resources | Publish worksheets and guides |
| CMS | Write blog posts, pages, testimonials, and read contact messages |
| Partnerships | Track MOUs and partnership records |

## 🏫 Publish a partner school

A school appears on the website only when both of these are true:

1. Status is **Active**
2. **MOU signed** is checked

Then add at least one active `SchoolProgram` if the school page should list classroom programs.

## 📰 Publish homepage and blog content

- Homepage hero text comes from the published `HomePage` record.
- Feature cards come from active `Feature` rows.
- Testimonials appear when they are featured and approved.
- Blog posts appear when status is published.

After saving, refresh http://127.0.0.1:5173 to see the change.

## 🎓 Issue a certificate

1. Confirm the student record exists.
2. Create or reuse a certificate template.
3. Create a certificate, set status to **Issued**, and save.
4. Copy the UUID and check it on http://127.0.0.1:5173/certificates

## ✉️ Read contact messages

Website contact submissions are stored as CMS contact messages. Open **Contact messages** in admin to read them. The public form does not send email by itself in local development.

## ⚠️ Staff habits

- Prefer seed or admin edits over changing the SQLite file by hand.
- Keep demo passwords off shared servers.
- After content edits, check both the API JSON and the matching website page.
