from datetime import timedelta
from io import BytesIO

from django.core.files.base import ContentFile
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify
from PIL import Image, ImageDraw, ImageFont

from accounts.models import CustomUser
from certificates.models import Certificate, CertificateTemplate
from cms.models import BlogPost, Testimonial
from core.models import FAQ, HomePage
from programs.models import Program, ProgramModule, ProgramProject
from resources.models import Resource, ResourceCategory
from schools.models import School, SchoolProgram
from skills.models import Skill, SkillArea
from students.models import Student, StudentProgramEnrollment, StudentSkillProgress
from trainers.models import Trainer, TrainerAssignment


def make_image(name: str, color: tuple[int, int, int], label: str) -> ContentFile:
    image = Image.new("RGB", (1200, 720), color)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1200, 16), fill=(201, 162, 39))
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
    except OSError:
        font = ImageFont.load_default()
        small = font
    draw.text((72, 250), "CAMDEEP", font=small, fill=(255, 255, 255))
    words = label.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= 1040:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    for index, line in enumerate(lines[:3]):
        draw.text((72, 310 + index * 64), line, font=font, fill=(255, 255, 255))
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return ContentFile(buffer.getvalue(), name=name)


class Command(BaseCommand):
    help = "Seed CAMDEEP demo content for the Svelte frontend and Django admin."

    def handle(self, *args, **options):
        call_command("load_initial_data")
        admin = self._user("admin", "CamdeepAdmin123!", "Amina", "Rahman", "admin", staff=True)
        trainer_user = self._user("trainer", "CamdeepTrainer123!", "Hassan", "Ali", "trainer")
        student_user = self._user("student", "CamdeepStudent123!", "Sara", "Khan", "student")

        HomePage.objects.get_or_create(
            title="Welcome to CAMDEEP",
            defaults={
                "hero_subtitle": "Empowering Minds. Transforming Futures.",
                "hero_description": (
                    "CAMDEEP brings project-based life skills into Grades 6-10 classrooms "
                    "through seven core competencies, trainer visits, and school partnerships."
                ),
                "cta_button_text": "Explore programs",
                "cta_button_url": "/programs",
                "is_published": True,
            },
        )

        faqs = [
            ("Who is CAMDEEP for?", "Students in Grades 6 to 10, their schools, trainers, and families.", "Program"),
            ("How long is a skill chapter?", "Each skill chapter lasts about one month and includes two 15-day projects.", "Program"),
            ("How do schools join?", "Schools sign an MOU, then appear on the partner schools page once the partnership is active.", "Partnership"),
            ("How are students assessed?", "Students complete worksheets, projects, and practical evaluations instead of rote exams.", "Assessment"),
        ]
        for index, (question, answer, category) in enumerate(faqs, start=1):
            FAQ.objects.get_or_create(
                question=question,
                defaults={"answer": answer, "category": category, "order": index, "is_active": True},
            )

        skill_areas = {
            "creativity": ["Idea generation", "Design thinking"],
            "analytical": ["Evidence reading", "Logical reasoning"],
            "management": ["Planning", "Team leadership"],
            "digital": ["Digital citizenship", "Tool fluency"],
            "entrepreneurship": ["Opportunity spotting", "Simple business models"],
            "ethics": ["Fair decisions", "Community responsibility"],
            "problem_solving": ["Problem framing", "Solution testing"],
        }
        for skill in Skill.objects.all():
            skill.learning_outcomes = (
                f"Explain {skill.get_name_display().lower()} in everyday classroom language\n"
                f"Complete a project that uses {skill.get_name_display().lower()}\n"
                "Reflect on growth with a trainer"
            )
            skill.save(update_fields=["learning_outcomes"])
            for order, area_name in enumerate(skill_areas.get(skill.name, []), start=1):
                SkillArea.objects.get_or_create(
                    skill=skill,
                    name=area_name,
                    defaults={"description": f"{area_name} practice for {skill.get_name_display()}.", "order": order},
                )

        programs = []
        for skill in Skill.objects.filter(is_active=True).order_by("order"):
            program, _ = Program.objects.get_or_create(
                slug=f"{skill.slug}-grade-8",
                defaults={
                    "name": f"{skill.get_name_display()} Lab",
                    "description": (
                        f"A one-month Grade 8 program that builds {skill.get_name_display().lower()} "
                        "through two classroom projects and trainer feedback."
                    ),
                    "skill": skill,
                    "target_grade": "8",
                    "duration_days": 30,
                    "learning_outcomes": "Apply the skill to a real school challenge\nPresent a finished project\nReflect on growth",
                    "status": "published",
                    "created_by": admin,
                },
            )
            programs.append(program)
            for number in (1, 2):
                project, _ = ProgramProject.objects.get_or_create(
                    program=program,
                    project_number=number,
                    defaults={
                        "title": f"{skill.get_name_display()} Project {number}",
                        "slug": f"{program.slug}-project-{number}",
                        "description": f"A 15-day project that turns {skill.get_name_display().lower()} into classroom action.",
                        "duration_days": 15,
                        "objectives": "Plan the work\nBuild a prototype\nShare results",
                        "deliverables": "Project journal\nFinal showcase",
                        "status": "active",
                        "order": number,
                    },
                )
                ProgramModule.objects.get_or_create(
                    project=project,
                    title="Kickoff workshop",
                    defaults={"content": "Introduce the challenge, teams, and success criteria.", "order": 1},
                )
                ProgramModule.objects.get_or_create(
                    project=project,
                    title="Studio week",
                    defaults={"content": "Students research, build, and revise with trainer feedback.", "order": 2},
                )

        schools_data = [
            {
                "name": "Superior College Lahore",
                "city": "Lahore",
                "principal_name": "Dr. Muhammad Ahmed",
                "principal_email": "principal@superior-college.edu",
                "students": 450,
                "year": 1985,
            },
            {
                "name": "Lahore Grammar School",
                "city": "Lahore",
                "principal_name": "Nadia Hussain",
                "principal_email": "principal@lgs.edu",
                "students": 620,
                "year": 1979,
            },
            {
                "name": "Beaconhouse Canal Campus",
                "city": "Lahore",
                "principal_name": "Omar Farooq",
                "principal_email": "principal@beaconhouse.edu",
                "students": 510,
                "year": 1975,
            },
        ]
        schools = []
        for item in schools_data:
            school, _ = School.objects.get_or_create(
                name=item["name"],
                defaults={
                    "slug": slugify(item["name"]),
                    "description": f"{item['name']} partners with CAMDEEP to deliver life-skills education.",
                    "principal_name": item["principal_name"],
                    "principal_email": item["principal_email"],
                    "principal_phone": "+92 300 1234567",
                    "street_address": "Main Campus Road",
                    "city": item["city"],
                    "state_province": "Punjab",
                    "postal_code": "54000",
                    "country": "Pakistan",
                    "total_students": item["students"],
                    "established_year": item["year"],
                    "website": "https://example.edu",
                    "status": "active",
                    "mou_signed": True,
                    "mou_date": timezone.now().date(),
                },
            )
            schools.append(school)

        trainer, _ = Trainer.objects.get_or_create(
            user=trainer_user,
            defaults={
                "employee_id": "TR-1001",
                "qualifications": "M.Ed\nCAMDEEP facilitator",
                "experience_years": 8,
                "bio": "Hassan coaches schools through project weeks and classroom observation.",
                "status": "active",
            },
        )
        trainer.skills_expertise.set(Skill.objects.all())
        for school in schools:
            TrainerAssignment.objects.get_or_create(
                trainer=trainer,
                school=school,
                program=programs[0],
                defaults={
                    "start_date": timezone.now().date() - timedelta(days=40),
                    "status": "active",
                    "visit_frequency": "Twice per month",
                },
            )
            for program in programs[:3]:
                SchoolProgram.objects.get_or_create(
                    school=school,
                    program=program,
                    grade_level="8",
                    defaults={
                        "start_date": timezone.now().date() - timedelta(days=20),
                        "status": "active",
                        "number_of_students": 32,
                    },
                )

        student, _ = Student.objects.get_or_create(
            user=student_user,
            defaults={
                "roll_number": "CD-8001",
                "school": schools[0],
                "grade": "8",
                "guardian_name": "Imran Khan",
                "guardian_email": "guardian@example.com",
                "status": "active",
            },
        )
        school_program = SchoolProgram.objects.filter(school=schools[0], program=programs[0], grade_level="8").first()
        if school_program:
            enrollment, _ = StudentProgramEnrollment.objects.get_or_create(
                student=student,
                program=programs[0],
                school_program=school_program,
                defaults={"status": "active", "progress_percentage": 45},
            )
            StudentSkillProgress.objects.get_or_create(
                enrollment=enrollment,
                skill=programs[0].skill,
                defaults={"current_level": "intermediate", "score": 48, "assessments_completed": 2},
            )

        category, _ = ResourceCategory.objects.get_or_create(
            slug="classroom-kits",
            defaults={"name": "Classroom kits", "description": "Worksheets and guides for teachers.", "icon": "📘", "order": 1},
        )
        resources = [
            ("Creativity worksheet pack", "worksheet", "Printable prompts for the first creativity project."),
            ("Trainer visit checklist", "pdf", "A simple checklist for the twice-monthly trainer visit."),
            ("Family guide to CAMDEEP", "article", "How parents can support project-based learning at home."),
        ]
        for title, resource_type, description in resources:
            Resource.objects.get_or_create(
                slug=slugify(title),
                defaults={
                    "title": title,
                    "description": description,
                    "category": category,
                    "resource_type": resource_type,
                    "author": "CAMDEEP Curriculum Team",
                    "status": "published",
                    "is_featured": True,
                    "created_by": admin,
                },
            )
        Resource.objects.filter(external_url="https://example.edu/resources").update(external_url=None)

        posts = [
            (
                "Why life skills belong in Grades 6-10",
                "CAMDEEP treats creativity, ethics, and problem solving as classroom subjects, not extras.",
            ),
            (
                "Inside a CAMDEEP project week",
                "Students plan, build, and present work while trainers coach teachers on the floor.",
            ),
            (
                "How partner schools use the MOU",
                "An active partnership needs a signed MOU, a school coordinator, and a trainer visit rhythm.",
            ),
        ]
        for title, excerpt in posts:
            post, created = BlogPost.objects.get_or_create(
                slug=slugify(title),
                defaults={
                    "title": title,
                    "excerpt": excerpt,
                    "content": f"{excerpt}\n\nCAMDEEP classrooms use projects, reflection, and public showcases to make learning visible.",
                    "category": "Insights",
                    "tags": "skills, schools, projects",
                    "author": admin,
                    "status": "published",
                    "published_date": timezone.now(),
                    "read_time_minutes": 4,
                },
            )
            post.featured_image.save(
                f"{post.slug}.png",
                make_image(f"{post.slug}.png", (22, 50, 92), title),
                save=True,
            )

        testimonials = [
            ("Sana Malik", "Grade 8 student", "I used to wait for the teacher to give the answer. Now our team tests ideas and presents them."),
            ("Farah Iqbal", "School coordinator", "The trainer visits keep the projects moving and give teachers a clear weekly rhythm."),
            ("Imran Shah", "Parent", "My daughter talks about ethics and entrepreneurship at dinner. That never happened with exam prep alone."),
        ]
        for name, title, content in testimonials:
            Testimonial.objects.get_or_create(
                author_name=name,
                defaults={
                    "author_title": title,
                    "content": content,
                    "rating": 5,
                    "status": "approved",
                    "featured": True,
                },
            )

        template, _ = CertificateTemplate.objects.get_or_create(
            name="Skill certificate",
            defaults={
                "template_type": "skill",
                "description": "Issued when a student completes a CAMDEEP skill program.",
                "template_file": make_image("skill-certificate.png", (212, 175, 55), "CAMDEEP"),
                "skill": programs[0].skill,
                "program": programs[0],
                "is_active": True,
            },
        )
        Certificate.objects.get_or_create(
            student=student,
            template=template,
            skill=programs[0].skill,
            defaults={
                "program": programs[0],
                "skill_level": "intermediate",
                "final_score": 78,
                "issued_by": admin,
                "status": "issued",
                "is_verified": True,
            },
        )

        self.stdout.write(self.style.SUCCESS("Demo data is ready."))
        self.stdout.write("Admin login: admin / CamdeepAdmin123!")
        self.stdout.write("Student login: student / CamdeepStudent123!")
        self.stdout.write("Trainer login: trainer / CamdeepTrainer123!")

    def _user(self, username, password, first_name, last_name, role, staff=False):
        user, created = CustomUser.objects.get_or_create(
            username=username,
            defaults={
                "email": f"{username}@camdeep.edu",
                "first_name": first_name,
                "last_name": last_name,
                "role": role,
                "is_staff": staff,
                "is_superuser": staff,
                "is_verified": True,
            },
        )
        if created or not user.check_password(password):
            user.set_password(password)
            user.role = role
            user.is_staff = staff
            user.is_superuser = staff
            user.save()
        return user
