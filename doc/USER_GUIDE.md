# 👤 User guide

This guide is for visitors, students, parents, and school staff who use the CAMDEEP website.

![CAMDEEP homepage](images/home.png)

## 🚪 Open the site

1. Start the API and website with the [setup guide](SETUP.md).
2. Open http://127.0.0.1:5173
3. Use the top menu for Home, About, Skills, Programs, Schools, Resources, and Blog.

On a phone, tap the menu button to open the same links.

<p align="center">
  <img src="images/home-mobile.png" alt="CAMDEEP homepage on mobile" width="280" />
  <img src="images/mobile-menu.png" alt="CAMDEEP mobile menu" width="280" />
</p>

## ℹ️ About CAMDEEP

Open **About** to read the vision, mission, and founder details.

![About page](images/about.png)

## 🏠 Homepage

The homepage shows:

- The CAMDEEP welcome message for Grades 6–10
- Counts for skills, programs, and partner schools
- The seven skill cards
- Why schools choose CAMDEEP
- Classroom testimonials
- Latest blog notes

Use **Explore programs** or **Partner schools** to jump into the catalog.

## 🧠 Browse the seven skills

Open **Skills** to see Creativity, Analytical Thinking, Management Skills, Digital Skills, Entrepreneurship, Ethics, and Problem Solving.

![Skills catalog](images/skills.png)

Open a skill to read:

- Learning outcomes
- Practice areas
- Proficiency levels from Beginner to Expert
- Related programs

![Creativity skill page](images/skill-detail.png)

## 📘 Explore programs

**Programs** lists published classroom programs. Each card shows the skill, grade, description, and duration.

![Programs](images/programs.png)

A program page shows learning outcomes and the two classroom projects, including objectives and workshop modules.

![Program detail](images/program-detail.png)

## 🏫 Find partner schools

A school appears on **Schools** only when its partnership is active and the MOU is signed.

![Partner schools](images/schools.png)

Open a school to see the principal, student count, active programs, and assigned trainers.

![School detail](images/school-detail.png)

## 📎 Use learning resources

**Resources** lists worksheets, checklists, and family guides.

![Resources](images/resources.png)

Open a resource to read the description. If a file or external link exists, the page shows a download or open button.

## 📰 Read the blog and FAQ

**Blog** shows published notes from classrooms and partnerships.

![Blog](images/blog.png)

![Blog post](images/blog-detail.png)

**FAQ** answers common questions. Click a question to expand it.

![FAQ](images/faq.png)

## ✉️ Contact CAMDEEP

Open **Contact**, fill in name, email, subject, and message, then send. A success message appears when the API stores the request.

![Contact form](images/contact.png)

You can also use:

- 📍 Lahore, Pakistan
- 📞 +92 316 8494258
- ✉️ info@camdeep.edu

## 🔐 Create an account or log in

### Register

1. Click **Join**
2. Enter username, email, name, and password
3. After success you land on your profile

![Register](images/register.png)

Public registration can create a student, parent, trainer, or school admin account. The website form currently registers a student.

### Log in

1. Click **Log in**
2. Enter username and password
3. The site stores a JWT in the browser and opens your profile

![Login](images/login.png)

Demo student:

- Username: `student`
- Password: `CamdeepStudent123!`

## 🎓 Student profile

After login, **Profile** shows:

- Your name, email, and role
- School, grade, and roll number when a student record exists
- Program progress
- Links to issued certificates

![Student profile](images/profile.png)

A newly registered account can log in even before a school creates the student record. In that case the profile shows the account details only.

Click **Log out** to clear the saved session.

## ✅ Verify a certificate

Anyone can check a certificate without logging in.

1. Open **Verify a certificate** from the footer
2. Paste the certificate ID
3. Click **Verify**

![Certificate verification](images/certificates.png)

Demo certificate ID:

```text
014cd3a1-3f53-4482-b501-7ec0fd62981b
```

| Result | Meaning |
| --- | --- |
| Valid certificate | The ID exists and the certificate status is issued |
| Certificate is not active | The ID exists, but the certificate is not issued |
| Enter a valid certificate ID. | The value is not a UUID |
| No certificate was found for that ID. | The UUID is well formed but unknown |

## 🧭 What staff do in admin

School operations, publishing, and certificate issuing happen in Django admin, not on the public website. See the [admin guide](ADMIN_GUIDE.md).

## ❓ Common questions

**Why is a school missing?**  
The public list only includes schools with status `active` and `mou_signed=True`.

**Why can I not see my enrollment?**  
The profile dashboard loads a student record linked to the logged-in user. Ask the school admin to create that record.

**Where do I change homepage text?**  
Staff edit Home Page, Features, FAQs, and Site Settings in Django admin. The website reads those records through the API.
