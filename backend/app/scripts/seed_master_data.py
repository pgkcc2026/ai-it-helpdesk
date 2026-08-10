from sqlalchemy import text

from app.core.database import engine


DEPARTMENTS = [
    {
        "code": "IT",
        "name": "IT Department",
        "is_active": True,
    },
    {
        "code": "HR",
        "name": "Human Resources",
        "is_active": True,
    },
    {
        "code": "SALES",
        "name": "Sales Department",
        "is_active": True,
    },
    {
        "code": "GENERAL",
        "name": "General Affairs",
        "is_active": True,
    },
]

ROLES = [
    {
        "name": "admin",
        "description": "System administrator",
    },
    {
        "name": "agent",
        "description": "IT helpdesk agent",
    },
    {
        "name": "user",
        "description": "General employee",
    },
]


def main() -> None:
    with engine.begin() as connection:
        database_name = connection.execute(
            text("SELECT current_database()")
        ).scalar_one()

        connection.execute(
            text(
                """
                INSERT INTO departments (
                    code,
                    name,
                    is_active
                )
                VALUES (
                    :code,
                    :name,
                    :is_active
                )
                ON CONFLICT (code)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    is_active = EXCLUDED.is_active
                """
            ),
            DEPARTMENTS,
        )

        connection.execute(
            text(
                """
                INSERT INTO roles (
                    name,
                    description
                )
                VALUES (
                    :name,
                    :description
                )
                ON CONFLICT (name)
                DO UPDATE SET
                    description = EXCLUDED.description
                """
            ),
            ROLES,
        )

        department_count = connection.execute(
            text("SELECT COUNT(*) FROM departments")
        ).scalar_one()

        role_count = connection.execute(
            text("SELECT COUNT(*) FROM roles")
        ).scalar_one()

    print(f"Database connected: {database_name}")
    print(f"Departments registered: {department_count}")
    print(f"Roles registered: {role_count}")
    print("Master data seed completed.")


if __name__ == "__main__":
    main()