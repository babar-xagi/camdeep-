from django_bolt import BoltAPI

from accounts.api import router as accounts_router
from certificates.api import router as certificates_router
from cms.api import router as cms_router
from core.api import router as core_router
from programs.api import router as programs_router
from resources.api import router as resources_router
from schools.api import router as schools_router
from skills.api import router as skills_router
from students.api import router as students_router

# Keep the API root unprefixed so Django admin can mount at /admin/.
# django-bolt applies BoltAPI.prefix to ASGI mounts as well as JSON routes.
api = BoltAPI()

api.include_router(core_router, prefix="/api")
api.include_router(accounts_router, prefix="/api")
api.include_router(skills_router, prefix="/api")
api.include_router(programs_router, prefix="/api")
api.include_router(schools_router, prefix="/api")
api.include_router(resources_router, prefix="/api")
api.include_router(cms_router, prefix="/api")
api.include_router(certificates_router, prefix="/api")
api.include_router(students_router, prefix="/api")


@api.get("/api/health", tags=["system"])
async def health() -> dict:
    return {"status": "ok", "service": "camdeep"}
