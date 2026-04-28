import uuid
from datetime import datetime
from enum import Enum
from typing import Optional


class Severity(str, Enum):
    CRITICAL = "critical"
    WARNING = "warning"
    INFO = "info"


class RunStatus(str, Enum):
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class TriggeredBy(str, Enum):
    MANUAL = "manual"
    SCHEDULED = "scheduled"


class ValidationItem:
    __slots__ = (
        "reference_code", "reference_id", "reference_name",
        "product_code", "product_sku", "color_name",
        "field", "rule", "severity", "message", "value",
    )

    def __init__(
        self,
        reference_code: str,
        reference_id: int,
        reference_name: str,
        field: str,
        rule: str,
        severity: Severity,
        message: str,
        product_code: Optional[int] = None,
        product_sku: Optional[str] = None,
        color_name: Optional[str] = None,
        value: Optional[str] = None,
    ) -> None:
        self.reference_code = reference_code
        self.reference_id = reference_id
        self.reference_name = reference_name
        self.product_code = product_code
        self.product_sku = product_sku
        self.color_name = color_name
        self.field = field
        self.rule = rule
        self.severity = severity
        self.message = message
        self.value = value

    def to_dict(self) -> dict:
        return {
            "reference_code": self.reference_code,
            "reference_id": self.reference_id,
            "reference_name": self.reference_name,
            "product_code": self.product_code,
            "product_sku": self.product_sku,
            "color_name": self.color_name,
            "field": self.field,
            "rule": self.rule,
            "severity": self.severity.value,
            "message": self.message,
            "value": self.value,
        }


class ValidationRun:
    def __init__(self, triggered_by: TriggeredBy) -> None:
        self.id: uuid.UUID = uuid.uuid4()
        self.started_at: datetime = datetime.utcnow()
        self.finished_at: Optional[datetime] = None
        self.status: RunStatus = RunStatus.RUNNING
        self.total_references: int = 0
        self.total_items: int = 0
        self.critical_count: int = 0
        self.warning_count: int = 0
        self.info_count: int = 0
        self.triggered_by: TriggeredBy = triggered_by
        self.error_message: Optional[str] = None
        self.items: list[ValidationItem] = []

    def finish(self, items: list[ValidationItem]) -> None:
        self.items = items
        self.total_items = len(items)
        self.critical_count = sum(1 for i in items if i.severity == Severity.CRITICAL)
        self.warning_count = sum(1 for i in items if i.severity == Severity.WARNING)
        self.info_count = sum(1 for i in items if i.severity == Severity.INFO)
        self.finished_at = datetime.utcnow()
        self.status = RunStatus.COMPLETED

    def fail(self, error: str) -> None:
        self.error_message = error
        self.finished_at = datetime.utcnow()
        self.status = RunStatus.FAILED
