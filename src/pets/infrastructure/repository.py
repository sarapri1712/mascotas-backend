from sqlmodel import SQLModel, Field, create_engine, Session, select
from src.pets.domain.valid_object import PetAge
from src.pets.domain.models import Pet
from src.pets.domain.repository import PetRepository

class PetModel(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    species: str
    age: int

engine = create_engine("sqlite:///pets.db")
SQLModel.metadata.create_all(engine)

class SQLModelPetRepository(PetRepository):
    def all(self) -> list[Pet]:
        with Session(engine) as session:
            pet_models = session.exec(select(PetModel)).all()
        return [
            Pet(
                name=pet_model.name,
                species=pet_model.species,
                age=PetAge(value=pet_model.age),
                id=pet_model.id
            )
            for pet_model in pet_models
        ]
        
    def get_by_id(self, id: int) -> Pet | None:
        with Session(engine) as session:
            pet_model = session.get(PetModel, id)
            if pet_model is None:
                return None
            return Pet(
                name=pet_model.name,
                species=pet_model.species,
                age=PetAge(value=pet_model.age),
                id=pet_model.id
            )
    
    def save(self, pet: Pet) -> Pet:
        pet_model = PetModel(
            name=pet.name(),
            species=pet.species(),
            age=pet.age().value
        )
        with Session(engine) as session:
            session.add(pet_model)
            session.commit()
            session.refresh(pet_model)
        return Pet(
            name=pet_model.name,
            species=pet_model.species,
            age=PetAge(value=pet_model.age),
            id=pet_model.id
        )

    def update(self, id: int, pet: Pet) -> Pet | None:
        with Session(engine) as session:
            pet_model = session.get(PetModel, id)
            if pet_model is None:
                return None
            pet_model.name = pet.name()
            pet_model.species = pet.species()
            pet_model.age = pet.age().value
            session.add(pet_model)
            session.commit()
            return Pet(
                name=pet_model.name,
                species=pet_model.species,
                age=PetAge(value=pet_model.age),
                id=pet_model.id
            )

    def delete(self, id: int) -> bool:
        with Session(engine) as session:
            pet_model = session.get(PetModel, id)
            if pet_model is None:
                return False
            session.delete(pet_model)
            session.commit()
            return True

