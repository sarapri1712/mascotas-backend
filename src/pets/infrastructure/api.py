from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.pets.domain.models import Pet
from src.pets.domain.exception import PetAgeNotValid
from src.pets.application.create_pet import CreatePet, CreatePetCommand
from src.pets.application.get_all_pets import GetAllPets
from src.pets.application.get_pet_by_id import GetPetById
from src.pets.application.update_pet import UpdatePet, UpdatePetCommand
from src.pets.application.delete_pet import DeletePet, DeletePetCommand
from src.pets.infrastructure.repository import SQLModelPetRepository

router = APIRouter(redirect_slashes=False)

class PetPayload(BaseModel):
    name: str
    species: str
    age: int
    
class PetResponse(BaseModel):
    id: int | None
    name: str
    species: str
    age: int
    
    @classmethod
    def from_domain(cls, pet: Pet) -> "PetResponse":
        return cls(
            id=pet.id(),
            name=pet.name(),
            species=pet.species(),
            age=pet.age().value
        )

class DeleteResponse(BaseModel):
    message: str

@router.post("/pets")
def create_pet(payload: PetPayload) -> PetResponse:
    try:
        pet = CreatePet(SQLModelPetRepository()).execute(
            CreatePetCommand(
                name=payload.name,
                species=payload.species,
                age=payload.age
            )
        )
    except PetAgeNotValid as exc:
        raise HTTPException(status_code=400, detail=str(exc) or "Age cannot be negative")
    return PetResponse.from_domain(pet)

@router.get("/pets")
def get_all_pets() -> list[PetResponse]:
    pets = GetAllPets(SQLModelPetRepository()).execute()
    return [PetResponse.from_domain(p) for p in pets]

@router.get("/pets/{id}")
def get_pet_by_id(id: int) -> PetResponse:
    pet = GetPetById(SQLModelPetRepository()).execute(id)
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet not found")
    return PetResponse.from_domain(pet)

@router.put("/pets/{id}")
def update_pet(id: int, payload: PetPayload) -> PetResponse:
    try:
        pet = UpdatePet(SQLModelPetRepository()).execute(
            UpdatePetCommand(
                id=id,
                name=payload.name,
                species=payload.species,
                age=payload.age
            )
        )
    except PetAgeNotValid as exc:
        raise HTTPException(status_code=400, detail=str(exc) or "Age cannot be negative")
        
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet not found")
    return PetResponse.from_domain(pet)

@router.delete("/pets/{id}")
def delete_pet(id: int) -> DeleteResponse:
    deleted = DeletePet(SQLModelPetRepository()).execute(
        DeletePetCommand(id=id)
    )
    if not deleted:
        raise HTTPException(status_code=404, detail="Pet not found")
    return DeleteResponse(message="Pet deleted successfully")
