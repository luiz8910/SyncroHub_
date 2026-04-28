from application.ports.totvs_port import TotvsPort
from application.ports.validation_port import ValidationPort
from domain.entities.validation import TriggeredBy, ValidationRun
from domain.services.validator import validate_references


class ValidarProdutosUseCase:
    def __init__(self, totvs: TotvsPort, repo: ValidationPort, page_size: int = 50) -> None:
        self._totvs = totvs
        self._repo = repo
        self._page_size = page_size

    async def execute(self, triggered_by: TriggeredBy = TriggeredBy.MANUAL) -> ValidationRun:
        run = ValidationRun(triggered_by=triggered_by)

        try:
            references = []
            page = 1

            while True:
                result = await self._totvs.get_products_page(page=page, page_size=self._page_size)
                references.extend(result.items)
                if not result.hasNext:
                    break
                page += 1

            run.total_references = len(references)
            items = validate_references(references)
            run.finish(items)

        except Exception as exc:
            run.fail(str(exc))

        await self._repo.save_run(run)
        return run
