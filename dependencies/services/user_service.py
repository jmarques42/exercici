from sqlalchemy.orm import Session
from dependencies.models.user import User
from dependencies.core.exceptions import BusinessError, NotFoundError
from dependencies.repositories import user_repo


def create_user(db: Session, name: str, email: str) -> User:
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        raise BusinessError(
            code="EMAIL_ALREADY_EXISTS",
            message="Já existe um usuário com este e-mail.",
            details={"email": email},
        )
    return user_repo.create(db, name=name, email=email)


def get_all(db: Session) -> list[User]:
    return user_repo.get_all(db)
