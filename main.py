from fastapi import FastAPI

from app.api.history_route import history_router
from app.api.user_route import router
app = FastAPI()
app.include_router(router)
app.include_router(history_router)