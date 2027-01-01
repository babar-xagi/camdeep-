from django.shortcuts import aget_object_or_404
from django_bolt import Router

from cms.models import BlogPost
from config.media import media_url

router = Router(prefix="/blog", tags=["blog"])


def post_card(post: BlogPost) -> dict:
    return {
        "id": post.id,
        "slug": post.slug,
        "title": post.title,
        "excerpt": post.excerpt,
        "category": post.category,
        "tags": [tag.strip() for tag in (post.tags or "").split(",") if tag.strip()],
        "read_time_minutes": post.read_time_minutes,
        "view_count": post.view_count,
        "published_date": post.published_date.isoformat() if post.published_date else None,
        "featured_image_url": media_url(post.featured_image),
        "author": post.author.get_full_name() if post.author else "CAMDEEP",
    }


@router.get("")
async def list_posts() -> list[dict]:
    queryset = BlogPost.objects.filter(status="published").select_related("author").order_by("-published_date")
    return [post_card(post) async for post in queryset]


@router.get("/{slug}")
async def get_post(slug: str) -> dict:
    post = await aget_object_or_404(BlogPost.objects.select_related("author"), slug=slug, status="published")
    post.view_count += 1
    await post.asave(update_fields=["view_count"])
    recent = []
    async for item in (
        BlogPost.objects.filter(status="published")
        .exclude(id=post.id)
        .select_related("author")
        .order_by("-published_date")[:3]
    ):
        recent.append(post_card(item))
    return {**post_card(post), "content": post.content, "recent_posts": recent}
