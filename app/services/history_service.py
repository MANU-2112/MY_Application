from sqlalchemy.orm import Session

from app.schemas.history_schema import HistoryQuest
from app.model.history import History


def history_insert(request: HistoryQuest, db: Session, answer: str):

    new_history = History(
        user_id=request.user_id,
        question=request.question,
        response=answer
    )

    try:
        db.add(new_history)
        db.commit()
        db.refresh(new_history)

        return new_history

    except Exception:
        db.rollback()
        raise