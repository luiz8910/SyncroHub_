from uuid import UUID

from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from adapters.repositories.models import ValidationItemModel, ValidationRunModel
from application.ports.validation_port import ValidationPort
from domain.entities.validation import (
    RunStatus, Severity, TriggeredBy, ValidationItem, ValidationRun,
)


def _model_to_run(model: ValidationRunModel) -> ValidationRun:
    run = ValidationRun(triggered_by=TriggeredBy(model.triggered_by))
    run.id = model.id
    run.started_at = model.started_at
    run.finished_at = model.finished_at
    run.status = RunStatus(model.status)
    run.total_references = model.total_references
    run.total_items = model.total_items
    run.critical_count = model.critical_count
    run.warning_count = model.warning_count
    run.info_count = model.info_count
    run.error_message = model.error_message
    run.items = [_model_to_item(i) for i in model.items]
    return run


def _model_to_item(m: ValidationItemModel) -> ValidationItem:
    return ValidationItem(
        reference_code=m.reference_code,
        reference_id=m.reference_id,
        reference_name=m.reference_name,
        product_code=m.product_code,
        product_sku=m.product_sku,
        color_name=m.color_name,
        field=m.field,
        rule=m.rule,
        severity=Severity(m.severity),
        message=m.message,
        value=m.value,
    )


class ValidationRepository(ValidationPort):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save_run(self, run: ValidationRun) -> None:
        model = ValidationRunModel(
            id=run.id,
            started_at=run.started_at,
            finished_at=run.finished_at,
            status=run.status.value,
            total_references=run.total_references,
            total_items=run.total_items,
            critical_count=run.critical_count,
            warning_count=run.warning_count,
            info_count=run.info_count,
            triggered_by=run.triggered_by.value,
            error_message=run.error_message,
            items=[
                ValidationItemModel(
                    run_id=run.id,
                    reference_code=i.reference_code,
                    reference_id=i.reference_id,
                    reference_name=i.reference_name,
                    color_name=i.color_name,
                    product_code=i.product_code,
                    product_sku=i.product_sku,
                    field=i.field,
                    rule=i.rule,
                    severity=i.severity.value,
                    message=i.message,
                    value=i.value,
                )
                for i in run.items
            ],
        )
        self._session.add(model)
        await self._session.commit()

    async def get_run(self, run_id: UUID) -> ValidationRun | None:
        result = await self._session.execute(
            select(ValidationRunModel).where(ValidationRunModel.id == run_id)
        )
        model = result.scalar_one_or_none()
        return _model_to_run(model) if model else None

    async def list_runs(self, limit: int = 20, offset: int = 0) -> list[ValidationRun]:
        result = await self._session.execute(
            select(ValidationRunModel)
            .order_by(desc(ValidationRunModel.started_at))
            .limit(limit)
            .offset(offset)
        )
        return [_model_to_run(m) for m in result.scalars().all()]

    async def get_last_run(self) -> ValidationRun | None:
        result = await self._session.execute(
            select(ValidationRunModel)
            .order_by(desc(ValidationRunModel.started_at))
            .limit(1)
        )
        model = result.scalar_one_or_none()
        return _model_to_run(model) if model else None
