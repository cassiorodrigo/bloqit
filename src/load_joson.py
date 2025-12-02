import json
from pathlib import Path
from typing import Literal, List, Dict, Generator, Union

from pydantic import ValidationError

from src.types_support import Bloq, Locker, Rent
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)


def load_fake_db(type: Literal['bloqs', 'lockers', 'rents']) -> List[Dict[str, str]]:
    """Json reader in a factory format"""
    file_name = f'{type}.json'
    path_to_file = Path(__file__).parent.parent
    with open(path_to_file / 'data' / file_name, 'r') as file:
        content = json.load(file)
        return content


def generate_all_of_entity(entity: Literal['bloqs', 'lockers', 'rents']) -> Generator[Union[Bloq, Locker, Rent]]:
    entity_class = {
        'bloqs': Bloq,
        'lockers': Locker,
        'rents': Rent
    }
    builder = entity_class.get(entity, None)
    for each_entity in load_fake_db(entity):
        entity_object = None
        try:
            if not builder:
                raise NoEntityName('Entity does not exist in database. Please, check the entity name.')
            entity_object = builder(**each_entity)
        except ValidationError as err:
            log.error(f"The following error was found during the instantiation of an entity: {err}")
            continue
        yield entity_object

def get_entity_by_id(entity: Literal['bloqs', 'lockers', 'rents'], entity_id) -> Union[Bloq, Locker, Rent] | None:
    for each_entity in generate_all_of_entity(entity):
        if entity == 'rents' and not each_entity.lockerId:
            log.error("This locker doesn't have an ID. Please fix it. ")
            continue
        if each_entity.id == entity_id:
            return each_entity
    return None


def get_entity_by_attribute(
        entity: Literal['bloqs', 'lockers', 'rents'],
        attribute: str,
        attribute_value: str
) -> Union[Bloq, Locker, Rent] | None:
    for each_entity in generate_all_of_entity(entity):
        if each_entity.__dict__.get(attribute) == attribute_value:
            return each_entity
    return None


class NoEntityName(Exception):
    ...

class NoLockerID(Exception):
    ...


if __name__ == "__main__":
    # entity = get_entity_by_attribute('bloqs', 'title', attribute_value="Luitton Vouis Champs Elysées")
    # print(entity)

    # entity2 = [rent for rent in get_entity_by_attribute('bloqs', attribute='address', attribute_value='101 Av. des Champs-Élysées, 75008 Paris, France')]
    # print(entity2)
    # all_lockers = [l for l in generate_all_of_entity('lockers')]
    # print(all_lockers)
    entities = list(get_entity_by_id('rents', '40efc6fd-f10c-4561-88bf-be916613377c'))
    print(entities)