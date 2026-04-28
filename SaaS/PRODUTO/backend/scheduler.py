from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from adapters.repositories.validation_repository import ValidationRepository
from adapters.services.totvs_client import TotvsClient
from application.use_cases.validar_produtos import ValidarProdutosUseCase
from config import get_settings
from database import AsyncSessionLocal
from domain.entities.validation import TriggeredBy

settings = get_settings()
scheduler = AsyncIOScheduler()


async def _run_scheduled_validation() -> None:
    async with AsyncSessionLocal() as session:
        repo = ValidationRepository(session)
        totvs = TotvsClient(settings)
        use_case = ValidarProdutosUseCase(totvs, repo, settings.validation_page_size)
        await use_case.execute(TriggeredBy.SCHEDULED)
        await totvs.aclose()


def setup_scheduler() -> AsyncIOScheduler:
    trigger = CronTrigger.from_crontab(settings.validation_cron)
    scheduler.add_job(_run_scheduled_validation, trigger, id="validacao_produto", replace_existing=True)
    return scheduler
