from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.schemas.user_schema import UserRequest
from app.services.user_service import user_insert

router=APIRouter(prefix="/api/user",tags=["user"])

@router.post("/insert")
def user_add(user:UserRequest, db:Session):
    return user_insert(user,db)