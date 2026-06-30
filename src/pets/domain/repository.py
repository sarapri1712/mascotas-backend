from abc import ABC, abstractmethod
from src.pets.domain.models import Pet

class PetRepository(ABC):
    @abstractmethod
    def all(self) -> list[Pet]: ...

    @abstractmethod
    def get_by_id(self, id: int) -> Pet | None: ...

    @abstractmethod
    def save(self, pet: Pet) -> Pet: ...

    @abstractmethod
    def update(self, id: int, pet: Pet) -> Pet | None: ...

    @abstractmethod
    def delete(self, id: int) -> bool: ...
