from contextlib import asynccontextmanager

from crud.database import init_db
from fastapi import FastAPI
from routers import users


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(users.router)


@app.get("/")
def hello():
    return {"message": "Flight Booking API"}
