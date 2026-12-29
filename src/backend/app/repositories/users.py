from app.database import connect
from app.schemas import UserRegister, UserRole


def create_user(data: UserRegister, password_hash: str, role: UserRole) -> dict:
    with connect() as conn:
        return conn.execute(
            """
            INSERT INTO users (first_name, last_name, email, phone, password_hash, role)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING *
            """,
            (
                data.first_name,
                data.last_name,
                data.email.lower(),
                data.phone,
                password_hash,
                role.value,
            ),
        ).fetchone()


def get_user_by_email(email: str) -> dict | None:
    with connect() as conn:
        return conn.execute("SELECT * FROM users WHERE email = %s", (email,)).fetchone()
