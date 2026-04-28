from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from adapters.api.schemas import ValidationRunOut, ValidationRunSummary
from adapters.repositories.validation_repository import ValidationRepository
from adapters.services.totvs_client import TotvsClient
from application.use_cases.exportar_csv import ExportarCsvUseCase
from application.use_cases.validar_produtos import ValidarProdutosUseCase
from config import get_settings
from database import get_db
from domain.entities.validation import TriggeredBy

router = APIRouter(prefix="/api/produto", tags=["produto"])
settings = get_settings()
totvs_client = TotvsClient(settings)


def _repo(db: AsyncSession = Depends(get_db)) -> ValidationRepository:
    return ValidationRepository(db)


@router.post("/validar", response_model=ValidationRunOut, summary="Dispara validação on-demand")
async def validar(repo: ValidationRepository = Depends(_repo)):
    use_case = ValidarProdutosUseCase(totvs_client, repo, settings.validation_page_size)
    run = await use_case.execute(TriggeredBy.MANUAL)
    return _run_to_out(run)


@router.get("/resultados", response_model=list[ValidationRunSummary], summary="Histórico de runs")
async def listar_resultados(
    limit: int = 20,
    offset: int = 0,
    repo: ValidationRepository = Depends(_repo),
):
    runs = await repo.list_runs(limit=limit, offset=offset)
    return [_run_to_summary(r) for r in runs]


@router.get("/resultados/{run_id}", response_model=ValidationRunOut, summary="Detalhe de um run")
async def detalhe_run(run_id: UUID, repo: ValidationRepository = Depends(_repo)):
    run = await repo.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run não encontrado")
    return _run_to_out(run)


@router.get("/exportar.csv", summary="Exporta último run em CSV")
async def exportar_csv(run_id: UUID | None = None, repo: ValidationRepository = Depends(_repo)):
    use_case = ExportarCsvUseCase(repo)
    csv_content = await use_case.execute(run_id)

    if not csv_content:
        raise HTTPException(status_code=404, detail="Nenhum resultado encontrado para exportar")

    return StreamingResponse(
        iter([csv_content]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=validacao_produto.csv"},
    )


def _run_to_out(run) -> ValidationRunOut:
    return ValidationRunOut(
        id=run.id,
        started_at=run.started_at,
        finished_at=run.finished_at,
        status=run.status,
        total_references=run.total_references,
        total_items=run.total_items,
        critical_count=run.critical_count,
        warning_count=run.warning_count,
        info_count=run.info_count,
        triggered_by=run.triggered_by,
        error_message=run.error_message,
        items=[
            {
                "reference_code": i.reference_code,
                "reference_id": i.reference_id,
                "reference_name": i.reference_name,
                "color_name": i.color_name,
                "product_code": i.product_code,
                "product_sku": i.product_sku,
                "field": i.field,
                "rule": i.rule,
                "severity": i.severity,
                "message": i.message,
                "value": i.value,
            }
            for i in run.items
        ],
    )


def _run_to_summary(run) -> ValidationRunSummary:
    return ValidationRunSummary(
        id=run.id,
        started_at=run.started_at,
        finished_at=run.finished_at,
        status=run.status,
        total_references=run.total_references,
        total_items=run.total_items,
        critical_count=run.critical_count,
        warning_count=run.warning_count,
        info_count=run.info_count,
        triggered_by=run.triggered_by,
    )
