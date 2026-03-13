from fastapi import FastAPI
from app.routes import sessions

app = FastAPI()

app.include_router(sessions.router)