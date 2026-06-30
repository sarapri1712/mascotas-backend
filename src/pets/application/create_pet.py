from dataclasses import dataclass
from src.pets.domain.models import Pet
from src.pets.domain.repository import PetRepository
from src.pets.domain.valid_object import PetAge

@dataclass
class CreatePetCommand:
    name: str
    species: str
    age: int

class CreatePet:
    def __init__(self, pet_repository: PetRepository):
        self._pet_repository = pet_repository

    def execute(self, command: CreatePetCommand) -> Pet:
        pet = Pet(
            name=command.name,
            species=command.species,
            age=PetAge(value=command.age)
        )
        return self._pet_repository.save(pet)
