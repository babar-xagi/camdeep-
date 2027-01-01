from uuid import UUID

from django.shortcuts import aget_object_or_404
from django_bolt import Router

from certificates.models import Certificate

router = Router(prefix="/certificates", tags=["certificates"])


@router.get("/verify/{certificate_id}")
async def verify_certificate(certificate_id: UUID) -> dict:
    certificate = await aget_object_or_404(
        Certificate.objects.select_related("student__user", "student__school", "skill", "program"),
        certificate_id=certificate_id,
    )
    return {
        "certificate_id": str(certificate.certificate_id),
        "status": certificate.status,
        "is_verified": certificate.status == "issued",
        "student_name": certificate.student.user.get_full_name() or certificate.student.user.username,
        "school": certificate.student.school.name,
        "title": str(certificate.get_certificate_name()),
        "skill": str(certificate.skill.get_name_display()) if certificate.skill else None,
        "program": certificate.program.name if certificate.program else None,
        "skill_level": certificate.skill_level,
        "final_score": certificate.final_score,
        "issue_date": certificate.issue_date.isoformat(),
        "expiry_date": certificate.expiry_date.isoformat() if certificate.expiry_date else None,
    }
