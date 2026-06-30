from dataclasses import dataclass
from src.pets.domain.exception import PetAgeNotValid

@dataclass(frozen=True, kw_only=True)
class PetAge:
    value: int
    
    def __post_init__(self) -> None:
        if self.value < 0:
            raise PetAgeNotValid
