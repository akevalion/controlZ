from fastapi import FastAPI
from app.api import routes_users
from app.models import models
from app.models.database import engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Life API")

app.include_router(routes_users.router)

@app.get("/")
def root():
    return {"message": "Hello from FastAPI!"}
