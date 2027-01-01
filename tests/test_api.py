import pytest
from django_bolt.testing import TestClient

from config.api import api
from skills.management.commands.seed_demo import Command as SeedCommand


@pytest.fixture
def client(db):
    SeedCommand().handle()
    with TestClient(api) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_public_catalog(client):
    skills = client.get("/api/skills")
    programs = client.get("/api/programs")
    schools = client.get("/api/schools")
    home = client.get("/api/home")

    assert skills.status_code == 200
    assert len(skills.json()) == 7
    assert programs.status_code == 200
    assert len(programs.json()) >= 7
    assert schools.status_code == 200
    assert len(schools.json()) == 3
    assert home.status_code == 200
    assert home.json()["stats"]["skills"] == 7


def test_skill_and_school_detail(client):
    skill = client.get("/api/skills/creativity")
    school = client.get("/api/schools/superior-college-lahore")
    program = client.get("/api/programs/creativity-grade-8")

    assert skill.status_code == 200
    assert skill.json()["name"] == "Creativity"
    assert len(skill.json()["learning_outcomes"]) == 3
    assert len(skill.json()["areas"]) == 2
    assert school.status_code == 200
    assert school.json()["mou_signed"] is True
    assert program.status_code == 200
    assert len(program.json()["projects"]) == 2


def test_auth_and_dashboard(client):
    login = client.post("/api/auth/login", json={"username": "student", "password": "CamdeepStudent123!"})
    assert login.status_code == 200
    token = login.json()["access_token"]

    me = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    dashboard = client.get("/api/me/dashboard", headers={"Authorization": f"Bearer {token}"})

    assert me.status_code == 200
    assert me.json()["username"] == "student"
    assert dashboard.status_code == 200
    assert dashboard.json()["student"]["roll_number"] == "CD-8001"


def test_register_and_contact(client):
    register = client.post(
        "/api/auth/register",
        json={
            "username": "newstudent",
            "email": "newstudent@example.com",
            "password": "StrongPass123!",
            "first_name": "New",
            "last_name": "Student",
        },
    )
    contact = client.post(
        "/api/contact",
        json={
            "name": "Parent",
            "email": "parent@example.com",
            "subject": "Partnership",
            "message": "We want to learn more about CAMDEEP.",
        },
    )

    assert register.status_code == 201
    assert "access_token" in register.json()
    assert contact.status_code == 201
