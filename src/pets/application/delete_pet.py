from dataclasses import dataclass
from src.pets.domain.repository import PetRepository

@dataclass
class DeletePetCommand:
    id: int

class DeletePet:
    def __init__(self, pet_repository: PetRepository):
        self._pet_repository = pet_repository

    def execute(self, command: DeletePetCommand) -> bool:
        return self._pet_repository.delete(command.id)
