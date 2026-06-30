import pytest
from src.pets.application.create_pet import CreatePet, CreatePetCommand
from src.pets.domain.models import Pet
from src.pets.domain.repository import PetRepository
from src.pets.domain.exception import PetAgeNotValid

class FakePetRepository(PetRepository):
    def __init__(self):
        self._pets = []
        
    def save(self, pet: Pet) -> Pet:
        self._pets.append(pet)
        return pet
        
    def all(self) -> list[Pet]:
        return list(self._pets)

    def get_by_id(self, id: int) -> Pet | None:
        return next((p for p in self._pets if p.id() == id), None)

    def update(self, id: int, pet: Pet) -> Pet | None:
        for index, p in enumerate(self._pets):
            if p.id() == id:
                self._pets[index] = pet
                return pet
        return None

    def delete(self, id: int) -> bool:
        initial_length = len(self._pets)
        self._pets = [p for p in self._pets if p.id() != id]
        return len(self._pets) < initial_length
    
class TestCreatePet:
    def test_create_pet(self) -> None:
        pet_repository = FakePetRepository()
        
        CreatePet(pet_repository).execute(
            CreatePetCommand(
                name="Toby",
                species="Perro",
                age=3
            )
        )
        pets = pet_repository.all()
        assert len(pets) == 1
    
    def test_create_pet_fails_with_invalid_age(self) -> None:
        pet_repository = FakePetRepository()
        
        with pytest.raises(PetAgeNotValid):
            CreatePet(pet_repository).execute(
                CreatePetCommand(
                    name="Toby",
                    species="Perro",
                    age=-5
                )
            )
        pets = pet_repository.all()
        assert len(pets) == 0


