from django.shortcuts import aget_object_or_404
from django_bolt import Router
from django_bolt.serializers import Serializer

from config.media import media_url, plain
from programs.models import Program
from skills.models import Skill

router = Router(prefix="/skills", tags=["skills"])


class SkillLevelOut(Serializer):
    id: int
    level: str
    description: str
    min_score: int
    max_score: int


class SkillAreaOut(Serializer):
    id: int
    name: str
    description: str | None = None
    order: int


def skill_card(skill: Skill) -> dict:
    return {
        "id": skill.id,
        "slug": skill.slug,
        "name": plain(skill.get_name_display()),
        "short_description": skill.short_description,
        "icon": skill.icon,
        "image_url": media_url(skill.image),
        "order": skill.order,
    }


@router.get("")
async def list_skills() -> list[dict]:
    skills = []
    async for skill in Skill.objects.filter(is_active=True).order_by("order"):
        skills.append(skill_card(skill))
    return skills


@router.get("/{slug}")
async def get_skill(slug: str) -> dict:
    skill = await aget_object_or_404(Skill, slug=slug, is_active=True)
    programs = []
    async for program in Program.objects.filter(skill=skill, status="published"):
        programs.append(
            {
                "id": program.id,
                "slug": program.slug,
                "name": program.name,
                "target_grade": program.target_grade,
                "duration_days": program.duration_days,
            }
        )
    levels = []
    async for level in skill.levels.all():
        levels.append(
            {
                "id": level.id,
                "level": level.level,
                "label": plain(level.get_level_display()),
                "description": level.description,
                "min_score": level.min_score,
                "max_score": level.max_score,
            }
        )
    areas = []
    async for area in skill.areas.all():
        areas.append(
            {
                "id": area.id,
                "name": area.name,
                "description": area.description,
                "order": area.order,
            }
        )
    return {
        **skill_card(skill),
        "description": skill.description,
        "learning_outcomes": skill.get_learning_outcomes(),
        "levels": levels,
        "areas": areas,
        "programs": programs,
    }
