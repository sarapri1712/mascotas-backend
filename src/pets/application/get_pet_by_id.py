from src.pets.domain.models import Pet
from src.pets.domain.repository import PetRepository

class GetPetById:
    def __init__(self, pet_repository: PetRepository):
        self._pet_repository = pet_repository

    def execute(self, id: int) -> Pet | None:
        return self._pet_repository.get_by_id(id)
