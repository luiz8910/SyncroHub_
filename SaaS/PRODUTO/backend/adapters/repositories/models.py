import uuid
from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base
from domain.entities.validation import RunStatus, Severity, TriggeredBy


class ValidationRunModel(Base):
    __tablename__ = "validation_runs"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    started_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())
    finished_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    status: Mapped[str] = mapped_column(Enum(RunStatus), default=RunStatus.RUNNING)
    total_references: Mapped[int] = mapped_column(Integer, default=0)
    total_items: Mapped[int] = mapped_column(Integer, default=0)
    critical_count: Mapped[int] = mapped_column(Integer, default=0)
    warning_count: Mapped[int] = mapped_column(Integer, default=0)
    info_count: Mapped[int] = mapped_column(Integer, default=0)
    triggered_by: Mapped[str] = mapped_column(Enum(TriggeredBy))
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)

    items: Mapped[list["ValidationItemModel"]] = relationship(
        back_populates="run", cascade="all, delete-orphan", lazy="selectin"
    )


class ValidationItemModel(Base):
    __tablename__ = "validation_items"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    run_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("validation_runs.id", ondelete="CASCADE"))
    reference_code: Mapped[str] = mapped_column(String(50))
    reference_id: Mapped[int] = mapped_column(Integer)
    reference_name: Mapped[str] = mapped_column(String(255))
    color_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    product_code: Mapped[int | None] = mapped_column(Integer, nullable=True)
    product_sku: Mapped[str | None] = mapped_column(String(50), nullable=True)
    field: Mapped[str] = mapped_column(String(100))
    rule: Mapped[str] = mapped_column(String(100))
    severity: Mapped[str] = mapped_column(Enum(Severity))
    message: Mapped[str] = mapped_column(Text)
    value: Mapped[str | None] = mapped_column(Text, nullable=True)

    run: Mapped["ValidationRunModel"] = relationship(back_populates="items")
