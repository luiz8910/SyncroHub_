from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from adapters.api.router import router
from database import create_tables
from scheduler import setup_scheduler


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    scheduler = setup_scheduler()
    scheduler.start()
    yield
    scheduler.shutdown()


app = FastAPI(
    title="SyncroHUB — Módulo Produto",
    description="Validação operacional de cadastro de produtos TOTVS Moda",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "ok"}
