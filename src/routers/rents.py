import logging
import uuid
from typing import List

from fastapi import APIRouter, HTTPException, status

from src.load_joson import generate_all_of_entity, get_entity_by_id, get_entity_by_attribute
from src.types_support import Rent, RentRequest, RentStatus, RentSize

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

rents_router = APIRouter(prefix='/rents', tags=['rents'])


@rents_router.get('/')
def get_all_rents() -> List[Rent]:
    return [rent for rent in generate_all_of_entity('rents')]


@rents_router.post(
    '/create',
    status_code=status.HTTP_201_CREATED,
    response_model=Rent,
    tags=['create'],
    summary='Create new rent'
)
async def create_new_rent(rent_request: RentRequest) -> Rent:
    bloq_id = get_entity_by_attribute('bloqs', 'address', attribute_value=rent_request.address)
    available_lockers_on_location = list(
        filter(
            lambda x: x.bloqId == bloq_id.id and not x.isOccupied,
            generate_all_of_entity('lockers')
        )
    )
    # TODO confirmation of order steps here...
    if len(available_lockers_on_location) < 1:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                            detail="No available lockers on this location. :( ")
    id_generation = uuid.uuid4()  # let's not think about collision for this exercise
    rent_size = getattr(RentSize, rent_request.size, None)
    if not rent_size:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                            detail="Couldn't find the rent size requested. :( ")
    rent = Rent(
        id=str(id_generation),
        lockerId=available_lockers_on_location[0].id,
        weight=rent_request.weight,
        size=rent_size,
        status=RentStatus.CREATED
    )
    return rent


@rents_router.get('/{rent_id}')
def get_rent_by_id(rent_id: str) -> Rent:
    rent = get_entity_by_id('rents', rent_id)
    if not rent:
        log.error("One of the rents doesn't have a Locker ID. Please check.")  # this is just for the specific case in the problem. more complex logic needed for real application
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                            detail="Couldn't load the rent properly. :( ")
    return rent

