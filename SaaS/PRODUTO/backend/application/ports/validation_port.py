from abc import ABC, abstractmethod
from uuid import UUID
from domain.entities.validation import ValidationRun


class ValidationPort(ABC):
    @abstractmethod
    async def save_run(self, run: ValidationRun) -> None:
        ...

    @abstractmethod
    async def get_run(self, run_id: UUID) -> ValidationRun | None:
        ...

    @abstractmethod
    async def list_runs(self, limit: int = 20, offset: int = 0) -> list[ValidationRun]:
        ...

    @abstractmethod
    async def get_last_run(self) -> ValidationRun | None:
        ...
