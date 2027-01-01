from django_bolt import CurrentUser, Router
from django_bolt.auth import IsAuthenticated, JWTAuthentication

from students.models import Student

router = Router(prefix="/me", tags=["dashboard"])


@router.get("/dashboard", auth=[JWTAuthentication()], guards=[IsAuthenticated()])
async def dashboard(user: CurrentUser) -> dict:
    student = await Student.objects.filter(user=user).select_related("school").afirst()
    if student is None:
        return {
            "role": user.role,
            "student": None,
            "enrollments": [],
            "certificates": [],
        }

    enrollments = []
    async for enrollment in student.program_enrollments.select_related("program__skill").prefetch_related(
        "skill_progress__skill"
    ):
        enrollments.append(
            {
                "id": enrollment.id,
                "status": enrollment.status,
                "progress_percentage": enrollment.progress_percentage,
                "program": enrollment.program.name,
                "skill": str(enrollment.program.skill.get_name_display()),
                "skills": [
                    {
                        "name": str(progress.skill.get_name_display()),
                        "level": progress.current_level,
                        "score": progress.score,
                    }
                    async for progress in enrollment.skill_progress.select_related("skill")
                ],
            }
        )

    certificates = []
    async for certificate in student.certificates.select_related("skill", "program"):
        certificates.append(
            {
                "certificate_id": str(certificate.certificate_id),
                "title": str(certificate.get_certificate_name()),
                "status": certificate.status,
                "issue_date": certificate.issue_date.isoformat(),
            }
        )

    return {
        "role": user.role,
        "student": {
            "roll_number": student.roll_number,
            "grade": student.grade,
            "school": student.school.name,
            "status": student.status,
        },
        "enrollments": enrollments,
        "certificates": certificates,
    }
