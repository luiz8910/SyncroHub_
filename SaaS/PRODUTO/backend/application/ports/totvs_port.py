from abc import ABC, abstractmethod
from domain.entities.produto import TotvsProductPage


class TotvsPort(ABC):
    @abstractmethod
    async def get_products_page(self, page: int, page_size: int) -> TotvsProductPage:
        ...
