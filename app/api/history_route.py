from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.schemas.history_schema import HistoryQuest
from app.services.history_service import history_insert

history_router=APIRouter()
@history_router.post("/history")
def history(request:HistoryQuest,db:Session):

    return   history_insert(request,db)