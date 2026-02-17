from src.animal.models import Animal
from src.common.repositories import BaseRepository


class AnimalRepository(BaseRepository):
    def __init__(self):
        super().__init__(Animal)