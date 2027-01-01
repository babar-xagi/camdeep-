from django.contrib.auth import aauthenticate
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django_bolt import CurrentUser, Router
from django_bolt.auth import IsAuthenticated, JWTAuthentication, create_jwt_for_user
from django_bolt.exceptions import BadRequest, Conflict, Unauthorized
from django_bolt.serializers import Serializer

from accounts.models import CustomUser
from config.media import media_url, plain

router = Router(prefix="/auth", tags=["auth"])

PUBLIC_ROLES = {"student", "parent", "trainer", "school_admin"}


class RegisterIn(Serializer):
    username: str
    email: str
    password: str
    first_name: str = ""
    last_name: str = ""
    role: str = "student"


class LoginIn(Serializer):
    username: str
    password: str


class ProfileUpdateIn(Serializer):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone_number: str | None = None
    bio: str | None = None
    city: str | None = None
    country: str | None = None


def user_payload(user: CustomUser) -> dict:
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "full_name": user.get_full_name() or user.username,
        "role": user.role,
        "role_label": plain(user.get_role_display()),
        "phone_number": user.phone_number,
        "bio": user.bio,
        "city": user.city,
        "country": user.country,
        "profile_picture_url": media_url(user.profile_picture),
        "is_verified": user.is_verified,
    }


@router.post("/register", status_code=201)
async def register(payload: RegisterIn) -> dict:
    username = payload.username.strip()
    email = payload.email.strip().lower()
    role = payload.role if payload.role in PUBLIC_ROLES else "student"

    if await CustomUser.objects.filter(username=username).aexists():
        raise Conflict(detail="That username is already taken.")
    if email and await CustomUser.objects.filter(email=email).aexists():
        raise Conflict(detail="That email is already registered.")

    user = CustomUser(
        username=username,
        email=email,
        first_name=payload.first_name.strip(),
        last_name=payload.last_name.strip(),
        role=role,
    )
    try:
        validate_password(payload.password, user=user)
    except ValidationError as exc:
        raise BadRequest(detail=" ".join(exc.messages)) from exc

    user.set_password(payload.password)
    await user.asave()
    return {
        "access_token": create_jwt_for_user(user),
        "token_type": "Bearer",
        "user": user_payload(user),
    }


@router.post("/login")
async def login(payload: LoginIn) -> dict:
    user = await aauthenticate(username=payload.username, password=payload.password)
    if user is None:
        raise Unauthorized(detail="Invalid username or password.", headers={"WWW-Authenticate": "Bearer"})
    if not user.is_active:
        raise Unauthorized(detail="This account is inactive.")
    return {
        "access_token": create_jwt_for_user(user),
        "token_type": "Bearer",
        "user": user_payload(user),
    }


@router.get("/me", auth=[JWTAuthentication()], guards=[IsAuthenticated()])
async def me(user: CurrentUser) -> dict:
    return user_payload(user)


@router.patch("/me", auth=[JWTAuthentication()], guards=[IsAuthenticated()])
async def update_me(payload: ProfileUpdateIn, user: CurrentUser) -> dict:
    updates = payload.dump(exclude_none=True)
    if "email" in updates:
        email = updates["email"].strip().lower()
        exists = await CustomUser.objects.filter(email=email).exclude(id=user.id).aexists()
        if exists:
            raise Conflict(detail="That email is already registered.")
        updates["email"] = email
    for field, value in updates.items():
        setattr(user, field, value)
    await user.asave()
    return user_payload(user)
