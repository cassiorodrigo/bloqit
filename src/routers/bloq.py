from typing import List

from fastapi import APIRouter, HTTPException, status

from src.load_joson import generate_all_of_entity, get_entity_by_id
from src.types_support import Bloq

bloq_router = APIRouter(prefix='/bloqs', tags=['bloq'])


@bloq_router.get('/')
def get_all_bloqs() -> List[Bloq]:
    return [bloq for bloq in generate_all_of_entity('bloqs')]

@bloq_router.get('/{bloq_id}')
def get_bloq_by_id(bloq_id: str) -> Bloq:
    bloq = get_entity_by_id('bloqs', bloq_id)
    if not bloq:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="No Bloq found witth this id")
    return bloq