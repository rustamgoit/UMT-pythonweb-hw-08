from fastapi import FastAPI

from app.database.db import Base, engine
from app.routes.contacts import router as contacts_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Contacts REST API",
    description="REST API for storing and managing contacts",
    version="1.0.0",
)

app.include_router(contacts_router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Contacts API is running. Open /docs for Swagger."}
