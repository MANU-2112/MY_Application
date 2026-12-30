from sqlalchemy.orm import Session

from app.model.user import User
from app.schemas.user_schema import UserRequest
from app.utils.security import hash_password


def user_insert(user: UserRequest, db: Session):

    new_user = User(
        username=user.username,
        mobile=user.mobile,
        email=user.email,
        password_hash=hash_password(user.password)
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    except Exception:
        db.rollback()
        raise