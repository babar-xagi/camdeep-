from django.shortcuts import aget_object_or_404
from django_bolt import Router

from config.media import media_url
from schools.models import School

router = Router(prefix="/schools", tags=["schools"])


def school_card(school: School) -> dict:
    return {
        "id": school.id,
        "slug": school.slug,
        "name": school.name,
        "description": school.description,
        "city": school.city,
        "state_province": school.state_province,
        "country": school.country,
        "principal_name": school.principal_name,
        "total_students": school.total_students,
        "established_year": school.established_year,
        "website": school.website,
        "logo_url": media_url(school.logo),
        "mou_signed": school.mou_signed,
        "target_grades": school.get_target_grades(),
    }


@router.get("")
async def list_schools() -> list[dict]:
    queryset = School.objects.filter(status="active", mou_signed=True).order_by("name")
    return [school_card(school) async for school in queryset]


@router.get("/{slug}")
async def get_school(slug: str) -> dict:
    school = await aget_object_or_404(School, slug=slug, status="active", mou_signed=True)
    programs = []
    async for item in school.school_programs.filter(status="active").select_related("program__skill"):
        programs.append(
            {
                "id": item.id,
                "grade_level": item.grade_level,
                "start_date": item.start_date.isoformat(),
                "number_of_students": item.number_of_students,
                "program": {
                    "slug": item.program.slug,
                    "name": item.program.name,
                    "skill": str(item.program.skill.get_name_display()),
                },
            }
        )
    trainers = []
    async for trainer in school.trainers.select_related("user"):
        trainers.append(
            {
                "id": trainer.id,
                "name": trainer.user.get_full_name() or trainer.user.username,
                "bio": trainer.bio,
                "experience_years": trainer.experience_years,
            }
        )
    return {
        **school_card(school),
        "street_address": school.street_address,
        "postal_code": school.postal_code,
        "admin_contact_name": school.admin_contact_name,
        "programs": programs,
        "trainers": trainers,
    }
