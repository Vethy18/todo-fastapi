from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlmodel import SQLModel
from app.database import engine
from app.api.routers import router


@asynccontextmanager
async def lifespan(app: FastAPI):

    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(
    title="Todo API",
    description="Une API RESTful de gestion de tâches développée avec FastAPI et SQLModel.",
    version="1.0.0",
    lifespan=lifespan,
)

#  Inclusion of routes  API
app.include_router(router)


#  Endpoint racine simple
@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l’API Todo FastAPI ! "}
