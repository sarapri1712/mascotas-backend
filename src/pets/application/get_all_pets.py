from src.pets.domain.models import Pet
from src.pets.domain.repository import PetRepository

class GetAllPets:
    def __init__(self, pet_repository: PetRepository):
        self._pet_repository = pet_repository

    def execute(self) -> list[Pet]:
        return self._pet_repository.all()
