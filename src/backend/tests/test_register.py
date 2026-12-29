"""Tests de POST /api/auth/register."""

from concurrent.futures import ThreadPoolExecutor
from datetime import date

import pytest
from fastapi.testclient import TestClient

from app.security import verify_password

URL = "/api/auth/register"
PASSWORD = "contraseña-segura-123"

VALID = {
    "first_name": "Ana",
    "last_name": "García",
    "email": "ana.garcia@example.com",
    "phone": "+34 600 123 456",
    "password": PASSWORD,
}


def payload(**overrides) -> dict:
    """Cuerpo válido de registro; `None` elimina el campo."""
    body = {**VALID, **overrides}
    return {key: value for key, value in body.items() if value is not None}


def count_users(db) -> int:
    return db.execute("SELECT count(*) AS n FROM users").fetchone()["n"]


def get_user(db, email: str) -> dict | None:
    return db.execute("SELECT * FROM users WHERE email = %s", (email,)).fetchone()


# --- Registro correcto -------------------------------------------------------


def test_register_returns_201_with_the_new_user(client: TestClient):
    response = client.post(URL, json=VALID)

    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["user_id"], int)
    assert body["first_name"] == "Ana"
    assert body["last_name"] == "García"
    assert body["email"] == "ana.garcia@example.com"
    assert body["phone"] == "+34 600 123 456"
    assert body["role"] == "CANDIDATE"
    assert body["is_active"] is True
    date.fromisoformat(body["registration_date"])


def test_register_response_exposes_no_secrets(client: TestClient):
    response = client.post(URL, json=VALID)

    assert set(response.json()) == {
        "user_id",
        "first_name",
        "last_name",
        "email",
        "phone",
        "role",
        "is_active",
        "registration_date",
    }
    assert PASSWORD not in response.text
    assert "argon2" not in response.text


def test_register_persists_the_user_in_the_database(client: TestClient, db):
    body = client.post(URL, json=VALID).json()

    row = get_user(db, "ana.garcia@example.com")
    assert row is not None
    assert row["user_id"] == body["user_id"]
    assert row["first_name"] == "Ana"
    assert row["last_name"] == "García"
    assert row["phone"] == "+34 600 123 456"
    assert row["role"] == "CANDIDATE"
    assert row["is_active"] is True
    assert row["entra_oid"] is None


def test_register_stores_an_argon2_hash_never_the_password(client: TestClient, db):
    client.post(URL, json=VALID)

    stored = get_user(db, VALID["email"])["password_hash"]
    assert stored != PASSWORD
    assert stored.startswith("$argon2id$")
    assert verify_password(PASSWORD, stored)
    assert not verify_password("otra-contraseña", stored)


def test_same_password_gets_a_different_hash_for_each_user(client: TestClient, db):
    client.post(URL, json=payload(email="uno@example.com"))
    client.post(URL, json=payload(email="dos@example.com"))

    first = get_user(db, "uno@example.com")["password_hash"]
    second = get_user(db, "dos@example.com")["password_hash"]
    assert first != second


def test_register_accepts_accents_and_trims_names(client: TestClient):
    response = client.post(
        URL, json=payload(first_name="  José Ñandú  ", last_name=" O'Brien-Pérez ")
    )

    assert response.status_code == 201
    assert response.json()["first_name"] == "José Ñandú"
    assert response.json()["last_name"] == "O'Brien-Pérez"


@pytest.mark.parametrize("phone", ["600123456", "+34 600 123 456", "(91) 555-12-34"])
def test_register_accepts_valid_phone_formats(client: TestClient, phone: str):
    response = client.post(URL, json=payload(phone=phone))

    assert response.status_code == 201
    assert response.json()["phone"] == phone


@pytest.mark.parametrize("length", [8, 128])
def test_register_accepts_password_length_limits(client: TestClient, length: int):
    response = client.post(URL, json=payload(password="a" * length))

    assert response.status_code == 201


def test_registered_user_can_log_in(client: TestClient):
    client.post(URL, json=VALID)

    response = client.post(
        "/api/auth/login", json={"email": VALID["email"], "password": PASSWORD}
    )

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


# --- Emails ------------------------------------------------------------------


def test_register_stores_the_email_in_lowercase(client: TestClient, db):
    response = client.post(URL, json=payload(email="Ana.Garcia@EXAMPLE.com"))

    assert response.status_code == 201
    assert response.json()["email"] == "ana.garcia@example.com"
    assert get_user(db, "ana.garcia@example.com") is not None


def test_register_rejects_duplicate_email_with_409(client: TestClient, db):
    assert client.post(URL, json=VALID).status_code == 201

    response = client.post(URL, json=payload(first_name="Otra", password="otra-clave-123"))

    assert response.status_code == 409
    assert response.json() == {"detail": "Email is already registered"}
    assert count_users(db) == 1


def test_duplicate_email_ignores_letter_case(client: TestClient, db):
    client.post(URL, json=payload(email="ana@example.com"))

    response = client.post(URL, json=payload(email="ANA@Example.com"))

    assert response.status_code == 409
    assert count_users(db) == 1


def test_duplicate_register_does_not_change_the_existing_user(client: TestClient, db):
    client.post(URL, json=VALID)
    before = get_user(db, VALID["email"])

    client.post(URL, json=payload(first_name="Intruso", password="clave-del-intruso"))

    after = get_user(db, VALID["email"])
    assert after == before
    assert verify_password(PASSWORD, after["password_hash"])


def test_concurrent_registrations_of_the_same_email_create_one_user(db):
    """La unicidad la garantiza la base de datos, no una comprobación previa."""

    def register(_: int) -> int:
        from app.main import app

        return TestClient(app).post(URL, json=VALID).status_code

    with ThreadPoolExecutor(max_workers=4) as pool:
        statuses = sorted(pool.map(register, range(4)))

    assert statuses == [201, 409, 409, 409]
    assert count_users(db) == 1


# --- Seguridad: el cliente no decide sus permisos ---------------------------------


def test_register_ignores_role_is_active_and_user_id_sent_by_the_client(
    client: TestClient, db
):
    response = client.post(
        URL, json=payload(role="MANAGEMENT", is_active=False, user_id=999)
    )

    assert response.status_code == 201
    body = response.json()
    assert body["role"] == "CANDIDATE"
    assert body["is_active"] is True
    assert body["user_id"] != 999
    row = get_user(db, VALID["email"])
    assert row["role"] == "CANDIDATE"
    assert row["is_active"] is True


def test_register_does_not_accept_a_sql_injection_in_the_fields(client: TestClient, db):
    evil = "Robert'); DROP TABLE users;--"

    response = client.post(URL, json=payload(first_name=evil))

    assert response.status_code == 201
    assert response.json()["first_name"] == evil
    assert get_user(db, VALID["email"])["first_name"] == evil


# --- Validación (422) --------------------------------------------------------


@pytest.mark.parametrize(
    "email", ["no-es-un-email", "sin-dominio@", "@sin-usuario.com", "con espacios@x.com", ""]
)
def test_register_rejects_invalid_emails(client: TestClient, db, email: str):
    response = client.post(URL, json=payload(email=email))

    assert response.status_code == 422
    assert count_users(db) == 0


@pytest.mark.parametrize("password", ["", "1234567", "a" * 129])
def test_register_rejects_passwords_outside_the_length_limits(
    client: TestClient, db, password: str
):
    response = client.post(URL, json=payload(password=password))

    assert response.status_code == 422
    assert count_users(db) == 0


@pytest.mark.parametrize(
    "field,value",
    [
        ("first_name", ""),
        ("first_name", "   "),
        ("first_name", "a" * 101),
        ("first_name", "Ana\x00"),
        ("last_name", ""),
        ("last_name", "   "),
        ("last_name", "a" * 101),
        ("last_name", "García\x00"),
    ],
)
def test_register_rejects_invalid_names(client: TestClient, db, field: str, value: str):
    response = client.post(URL, json=payload(**{field: value}))

    assert response.status_code == 422
    assert count_users(db) == 0


def test_register_accepts_names_of_100_characters(client: TestClient):
    response = client.post(URL, json=payload(first_name="a" * 100))

    assert response.status_code == 201


@pytest.mark.parametrize(
    "phone",
    ["", "12345", "abcdefgh", "+34 600 12a 456", "1" * 21, "++34600123456", "600;123456"],
)
def test_register_rejects_invalid_phones(client: TestClient, db, phone: str):
    response = client.post(URL, json=payload(phone=phone))

    assert response.status_code == 422
    assert count_users(db) == 0


@pytest.mark.parametrize(
    "missing", ["first_name", "last_name", "email", "phone", "password"]
)
def test_register_requires_every_field(client: TestClient, db, missing: str):
    response = client.post(URL, json=payload(**{missing: None}))

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", missing]
    assert count_users(db) == 0


@pytest.mark.parametrize("field", ["first_name", "last_name", "email", "phone", "password"])
def test_register_rejects_non_string_values(client: TestClient, db, field: str):
    response = client.post(URL, json=payload(**{field: 12345678}))

    assert response.status_code == 422
    assert count_users(db) == 0


@pytest.mark.parametrize("content", [None, "no es json", "[]", "null"])
def test_register_rejects_a_missing_or_malformed_body(
    client: TestClient, db, content: str | None
):
    response = client.post(URL, content=content, headers={"Content-Type": "application/json"})

    assert response.status_code == 422
    assert count_users(db) == 0


def test_validation_errors_do_not_echo_the_submitted_password(client: TestClient):
    secret = "corta1"

    response = client.post(URL, json=payload(password=secret))

    assert response.status_code == 422
    assert secret not in response.text
    for error in response.json()["detail"]:
        assert set(error) == {"type", "loc", "msg"}


def test_register_reports_every_invalid_field_at_once(client: TestClient):
    response = client.post(URL, json=payload(email="mal", password="corta", phone="x"))

    locations = {tuple(error["loc"]) for error in response.json()["detail"]}
    assert locations == {("body", "email"), ("body", "password"), ("body", "phone")}


def test_register_only_accepts_post(client: TestClient):
    assert client.get(URL).status_code == 405
    assert client.put(URL, json=VALID).status_code == 405
