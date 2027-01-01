from django_bolt import Router
from django_bolt.serializers import Serializer, computed_field

from cms.models import BlogPost, ContactMessage, Testimonial
from config.media import media_url
from core.models import FAQ, Feature, HomePage, SiteSetting
from programs.models import Program
from schools.models import School
from skills.models import Skill

router = Router(tags=["core"])


class FeatureOut(Serializer):
    id: int
    title: str
    description: str
    icon: str | None = None
    order: int


class FAQOut(Serializer):
    id: int
    question: str
    answer: str
    category: str | None = None
    order: int


class TestimonialOut(Serializer):
    id: int
    author_name: str
    author_title: str | None = None
    content: str
    rating: int
    featured: bool

    @computed_field
    def author_image_url(self) -> str | None:
        return None


class SiteOut(Serializer):
    site_name: str
    tagline: str
    description: str
    email: str
    phone_primary: str
    phone_secondary: str | None = None
    street_address: str
    city: str
    state: str
    postal_code: str
    country: str
    facebook_url: str | None = None
    twitter_url: str | None = None
    linkedin_url: str | None = None
    youtube_url: str | None = None
    instagram_url: str | None = None
    allow_registration: bool
    logo_url: str | None = None


class ContactIn(Serializer):
    name: str
    email: str
    subject: str
    message: str
    phone: str | None = None
    message_type: str | None = None


def _site_payload(site: SiteSetting | None) -> dict:
    if site is None:
        return {
            "site_name": "CAMDEEP",
            "tagline": "A Real-World Educational Framework with Global Competencies",
            "description": "CAMDEEP equips students with practical 21st-century skills.",
            "email": "info@camdeep.edu",
            "phone_primary": "+92 316 8494258",
            "phone_secondary": "+92 305 6256623",
            "street_address": "Purana Kahna, Near Superior College",
            "city": "Lahore",
            "state": "Punjab",
            "postal_code": "54600",
            "country": "Pakistan",
            "facebook_url": None,
            "twitter_url": None,
            "linkedin_url": None,
            "youtube_url": None,
            "instagram_url": None,
            "allow_registration": True,
            "logo_url": None,
        }
    data = SiteOut.from_model(site).dump()
    data["logo_url"] = media_url(site.logo)
    return data


@router.get("/site")
async def get_site() -> dict:
    site = await SiteSetting.objects.afirst()
    return _site_payload(site)


@router.get("/home")
async def get_home() -> dict:
    home = await HomePage.objects.filter(is_published=True).afirst()
    features = [FeatureOut.from_model(item).dump() async for item in Feature.objects.filter(is_active=True)]
    skills = []
    async for skill in Skill.objects.filter(is_active=True).order_by("order"):
        skills.append(
            {
                "id": skill.id,
                "slug": skill.slug,
                "name": str(skill.get_name_display()),
                "short_description": skill.short_description,
                "icon": skill.icon,
            }
        )
    testimonials = []
    async for item in Testimonial.objects.filter(featured=True, status="approved")[:3]:
        testimonials.append(
            {
                "id": item.id,
                "author_name": item.author_name,
                "author_title": item.author_title,
                "content": item.content,
                "rating": item.rating,
                "author_image_url": media_url(item.author_image),
            }
        )
    posts = []
    async for post in BlogPost.objects.filter(status="published").order_by("-published_date")[:3]:
        posts.append(
            {
                "id": post.id,
                "slug": post.slug,
                "title": post.title,
                "excerpt": post.excerpt,
                "category": post.category,
                "read_time_minutes": post.read_time_minutes,
                "published_date": post.published_date.isoformat() if post.published_date else None,
                "featured_image_url": media_url(post.featured_image),
            }
        )
    schools_count = await School.objects.filter(status="active", mou_signed=True).acount()
    programs_count = await Program.objects.filter(status="published").acount()
    return {
        "hero": {
            "title": home.title if home else "Welcome to CAMDEEP",
            "subtitle": home.hero_subtitle if home else "Empowering Minds. Transforming Futures.",
            "description": home.hero_description
            if home
            else "A project-based life-skills framework for students in Grades 6 to 10.",
            "cta_button_text": home.cta_button_text if home else "Explore programs",
            "cta_button_url": home.cta_button_url if home else "/programs",
            "image_url": media_url(home.hero_image) if home else None,
        },
        "features": features,
        "skills": skills,
        "testimonials": testimonials,
        "recent_posts": posts,
        "stats": {
            "skills": len(skills) or 7,
            "schools": schools_count,
            "programs": programs_count,
        },
    }


@router.get("/faqs")
async def list_faqs() -> list[FAQOut]:
    return FAQ.objects.filter(is_active=True).order_by("order")


@router.post("/contact", status_code=201)
async def create_contact(payload: ContactIn) -> dict:
    message = await ContactMessage.objects.acreate(
        name=payload.name.strip(),
        email=payload.email.strip(),
        phone=payload.phone,
        subject=payload.subject.strip(),
        message=payload.message.strip(),
        message_type=payload.message_type,
    )
    return {"id": message.id, "status": "received"}
