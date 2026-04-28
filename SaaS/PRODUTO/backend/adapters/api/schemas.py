from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel

from domain.entities.validation import RunStatus, Severity, TriggeredBy


class ValidationItemOut(BaseModel):
    reference_code: str
    reference_id: int
    reference_name: str
    color_name: Optional[str]
    product_code: Optional[int]
    product_sku: Optional[str]
    field: str
    rule: str
    severity: Severity
    message: str
    value: Optional[str]


class ValidationRunOut(BaseModel):
    id: UUID
    started_at: datetime
    finished_at: Optional[datetime]
    status: RunStatus
    total_references: int
    total_items: int
    critical_count: int
    warning_count: int
    info_count: int
    triggered_by: TriggeredBy
    error_message: Optional[str]
    items: list[ValidationItemOut] = []


class ValidationRunSummary(BaseModel):
    id: UUID
    started_at: datetime
    finished_at: Optional[datetime]
    status: RunStatus
    total_references: int
    total_items: int
    critical_count: int
    warning_count: int
    info_count: int
    triggered_by: TriggeredBy
