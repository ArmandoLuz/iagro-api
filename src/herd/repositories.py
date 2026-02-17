from src.common.repositories import BaseRepository
from src.herd.models import Herd


class HerdRepository(BaseRepository):
    def __init__(self):
        super().__init__(model=Herd)
