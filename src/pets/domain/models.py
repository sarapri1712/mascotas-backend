from src.pets.domain.valid_object import PetAge

class Pet:
    def __init__(self, name: str, species: str, age: PetAge, id:int | None = None):
        self._id = id
        self._name = name
        self._species = species
        self._age = age
        
    @classmethod
    def create(cls, name: str, species: str, age: PetAge) -> "Pet":
        return cls(name, species, age)

    def name(self) -> str:
        return self._name

    def species(self) -> str:
        return self._species

    def age(self) -> PetAge:
        return self._age

    def id(self) -> int | None:
        return self._id
