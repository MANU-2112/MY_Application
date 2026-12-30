from pydantic import BaseModel


class HistoryQuest(BaseModel):
    user_id: int
    question: str


class HistoryResponse(BaseModel):
    h_id: int
    user_id: int
    question: str
    response: str
    status: str