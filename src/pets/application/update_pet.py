from dataclasses import dataclass
from src.pets.domain.valid_object import PetAge
from src.pets.domain.models import Pet
from src.pets.domain.repository import PetRepository

@dataclass
class UpdatePetCommand:
    id: int
    name: str
    species: str
    age: int

class UpdatePet:
    def __init__(self, pet_repository: PetRepository):
        self._pet_repository = pet_repository

    def execute(self, command: UpdatePetCommand) -> Pet | None:
        pet_age = PetAge(value=command.age)
        pet = Pet(
            name=command.name,
            species=command.species,
            age=pet_age
        )
        return self._pet_repository.update(command.id, pet)
