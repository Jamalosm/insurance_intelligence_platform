from sqlalchemy.orm import Session

from models.role import Role


def seed_roles(db: Session):

    roles = [
        "ADMIN",
        "CLAIMS_MANAGER",
        "CLAIMS_PROCESSOR",
        "FRAUD_ANALYST",
        "CUSTOMER"
    ]

    for role_name in roles:

        existing_role = (
            db.query(Role)
            .filter(Role.name == role_name)
            .first()
        )

        if not existing_role:

            role = Role(
                name=role_name
            )

            db.add(role)

    db.commit()