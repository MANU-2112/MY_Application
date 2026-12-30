from pydantic import BaseModel


class UserRequest(BaseModel):
    username: str
    mobile: str
    email: str
    password_hash: str


class UserResponse(BaseModel):
    user_id: int
    username: str
    mobile: str
    email: str
    status: str