from typing import List

from fastapi import APIRouter, HTTPException, status

from src.load_joson import generate_all_of_entity, get_entity_by_id
from src.types_support import Locker

lockers_router = APIRouter(prefix='/lockers', tags=['lockers'])


@lockers_router.get('/')
def get_all_lockers() -> List[Locker]:
    return [locker for locker in generate_all_of_entity('lockers')]


@lockers_router.get('/available')
def get_availabe_lockers():
    res = [locker for locker in generate_all_of_entity('lockers') if not locker.isOccupied]
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="No available lockers in this location")
    return res


@lockers_router.get('/{locker_id}')
def get_locker_by_id(locker_id: str) -> Locker:
    locker = get_entity_by_id('lockers', locker_id)
    if not locker:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="No locker found with this id")
    return locker
