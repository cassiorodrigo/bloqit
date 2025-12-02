import logging

from fastapi import FastAPI

from src.routers.bloq import bloq_router
from src.routers.lockers import lockers_router
from src.routers.rents import rents_router

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)
api = FastAPI()

api.include_router(bloq_router)
api.include_router(lockers_router)
api.include_router(rents_router)


@api.get("/")
async def home():
    return {"msg": "Hello, Bloq.it!!!"}
