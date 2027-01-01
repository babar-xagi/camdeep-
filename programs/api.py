from django.shortcuts import aget_object_or_404
from django_bolt import Router

from config.media import media_url, plain
from programs.models import Program

router = Router(prefix="/programs", tags=["programs"])


def program_card(program: Program) -> dict:
    return {
        "id": program.id,
        "slug": program.slug,
        "name": program.name,
        "description": program.description,
        "target_grade": program.target_grade,
        "duration_days": program.duration_days,
        "thumbnail_url": media_url(program.thumbnail),
        "skill": {
            "id": program.skill.id,
            "slug": program.skill.slug,
            "name": plain(program.skill.get_name_display()),
            "icon": program.skill.icon,
        },
    }


@router.get("")
async def list_programs(grade: str | None = None, skill: str | None = None) -> list[dict]:
    queryset = Program.objects.filter(status="published").select_related("skill").order_by("skill__order", "target_grade")
    if grade:
        queryset = queryset.filter(target_grade=grade)
    if skill:
        queryset = queryset.filter(skill__slug=skill)
    return [program_card(program) async for program in queryset]


@router.get("/{slug}")
async def get_program(slug: str) -> dict:
    program = await aget_object_or_404(
        Program.objects.select_related("skill").prefetch_related("projects__modules"),
        slug=slug,
        status="published",
    )
    related = []
    async for item in (
        Program.objects.filter(skill=program.skill, status="published")
        .exclude(id=program.id)
        .select_related("skill")[:3]
    ):
        related.append(program_card(item))

    projects = []
    async for project in program.projects.filter(status="active").order_by("order", "project_number"):
        modules = []
        async for module in project.modules.all():
            modules.append(
                {"id": module.id, "title": module.title, "content": module.content, "order": module.order}
            )
        projects.append(
            {
                "id": project.id,
                "slug": project.slug,
                "title": project.title,
                "description": project.description,
                "project_number": project.project_number,
                "duration_days": project.duration_days,
                "objectives": project.get_objectives(),
                "deliverables": project.get_deliverables(),
                "resources": project.resources,
                "modules": modules,
            }
        )

    return {
        **program_card(program),
        "learning_outcomes": program.get_learning_outcomes(),
        "projects": projects,
        "related_programs": related,
    }
