from enum import Enum
from typing import Optional

from pydantic import BaseModel


class RentSize(Enum):
    XS = "XS"
    S = "S"
    M = "M"
    L = "L"
    XL = "XL"


class RentStatus(Enum):
    """
    From the provided documentation, this should be an enum and should map to a string.
    RentStatus will be used in "Rent" type.
    :param CREATED: str 
    :param WAITING_DROPOFF: str
    :param WAITING_PICKUP: str
    :param DELIVERED: str
       
    """
    CREATED = "CREATED"
    WAITING_DROPOFF = "WAITING_DROPOFF"
    WAITING_PICKUP = "WAITING_PICKUP"
    DELIVERED = "DELIVERED"

class LockerStatus(Enum):  # do we need to inherit from string so it behaves as a string too (not use '.value')?
    """From the provided documentation, this should be an enum and should map to a string. """
    OPEN = "OPEN"
    CLOSED = "CLOSED"


class Bloq(BaseModel):
    """
    This is a type not an enum, so we can go with dataclass here.
    Bloqs is the most basic class and will hold locations (address) where bloqs are.
    :param id: str UUID string that identifies the "bloq".
    :param title: str the name of the "bloq" for this id and location.
    :param address: str the address where the "bloq" is located.
    """
    id: str
    title: str
    address: str


class Locker(BaseModel):
    id: str
    bloqId: str
    status: LockerStatus
    isOccupied: bool


class Rent(BaseModel):
  id: str
  weight: float
  size: RentSize
  status: RentStatus
  lockerId: Optional[str] = None


class RentRequest(BaseModel):
    address: str
    size: str
    weight: float


if __name__ == "__main__":
    from_db = {'id': '50be06a8-1dec-4b18-a23c-e98588207752', 'lockerId': None, 'size': 'M', 'status': 'CREATED', 'weight': 5}
    required_fields = Rent.model_json_schema()
    print(required_fields)
    # rent = Rent(**from_db)
    # print(rent)