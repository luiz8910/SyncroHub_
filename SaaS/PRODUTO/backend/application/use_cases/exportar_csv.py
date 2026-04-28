import csv
import io
from uuid import UUID

from application.ports.validation_port import ValidationPort


HEADERS = [
    "reference_code", "reference_id", "reference_name",
    "color_name", "product_code", "product_sku",
    "severity", "field", "rule", "message", "value",
]


class ExportarCsvUseCase:
    def __init__(self, repo: ValidationPort) -> None:
        self._repo = repo

    async def execute(self, run_id: UUID | None = None) -> str:
        if run_id:
            run = await self._repo.get_run(run_id)
        else:
            run = await self._repo.get_last_run()

        if not run or not run.items:
            return ""

        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=HEADERS, extrasaction="ignore")
        writer.writeheader()

        for item in sorted(run.items, key=lambda i: (i.severity.value, i.reference_code)):
            writer.writerow(item.to_dict())

        return buffer.getvalue()
