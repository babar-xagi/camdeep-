from django.shortcuts import aget_object_or_404
from django_bolt import Router
from django_bolt.responses import FileResponse

from config.media import media_url
from resources.models import Resource, ResourceCategory

router = Router(prefix="/resources", tags=["resources"])


def resource_card(resource: Resource) -> dict:
    return {
        "id": resource.id,
        "slug": resource.slug,
        "title": resource.title,
        "description": resource.description,
        "resource_type": resource.resource_type,
        "resource_type_label": str(resource.get_resource_type_display()),
        "author": resource.author,
        "download_count": resource.download_count,
        "view_count": resource.view_count,
        "is_featured": resource.is_featured,
        "thumbnail_url": media_url(resource.thumbnail),
        "external_url": resource.external_url,
        "has_file": bool(resource.file),
        "category": (
            {"name": resource.category.name, "slug": resource.category.slug} if resource.category else None
        ),
    }


@router.get("")
async def list_resources(category: str | None = None) -> dict:
    queryset = Resource.objects.filter(status="published").select_related("category").order_by("-created_at")
    if category:
        queryset = queryset.filter(category__slug=category)
    categories = [
        {"name": item.name, "slug": item.slug, "icon": item.icon}
        async for item in ResourceCategory.objects.all()
    ]
    return {
        "categories": categories,
        "items": [resource_card(resource) async for resource in queryset],
    }


@router.get("/{slug}")
async def get_resource(slug: str) -> dict:
    resource = await aget_object_or_404(
        Resource.objects.select_related("category"),
        slug=slug,
        status="published",
    )
    resource.view_count += 1
    await resource.asave(update_fields=["view_count"])
    data = resource_card(resource)
    related_skills = []
    async for skill in resource.related_skills.all():
        related_skills.append({"slug": skill.slug, "name": str(skill.get_name_display())})
    data["related_skills"] = related_skills
    data["publication_date"] = resource.publication_date.isoformat() if resource.publication_date else None
    return data


@router.get("/{slug}/download")
async def download_resource(slug: str) -> FileResponse:
    resource = await aget_object_or_404(Resource, slug=slug, status="published")
    if not resource.file:
        from django_bolt.exceptions import NotFound

        raise NotFound(detail="This resource has no downloadable file.")
    resource.download_count += 1
    await resource.asave(update_fields=["download_count"])
    return FileResponse(resource.file.path, filename=resource.file.name.split("/")[-1])
