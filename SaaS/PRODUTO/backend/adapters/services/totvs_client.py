import asyncio
import time
from typing import Optional

import httpx

from application.ports.totvs_port import TotvsPort
from config import Settings
from domain.entities.produto import TotvsProductPage


class TokenManager:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._access_token: Optional[str] = None
        self._refresh_token: Optional[str] = None
        self._expires_at: float = 0.0
        self._lock = asyncio.Lock()

    async def get_token(self, client: httpx.AsyncClient) -> str:
        async with self._lock:
            if self._access_token and time.monotonic() < self._expires_at - 30:
                return self._access_token

            if self._refresh_token:
                try:
                    return await self._do_refresh(client)
                except httpx.HTTPStatusError:
                    pass

            return await self._do_login(client)

    async def _do_login(self, client: httpx.AsyncClient) -> str:
        resp = await client.post(
            self._settings.totvs_auth_url,
            data={
                "grant_type": "password",
                "username": self._settings.totvs_username,
                "password": self._settings.totvs_password,
                "client_id": self._settings.totvs_client_id,
                "client_secret": self._settings.totvs_client_secret,
            },
        )
        resp.raise_for_status()
        return self._store(resp.json())

    async def _do_refresh(self, client: httpx.AsyncClient) -> str:
        resp = await client.post(
            self._settings.totvs_auth_url,
            data={
                "grant_type": "refresh_token",
                "refresh_token": self._refresh_token,
                "client_id": self._settings.totvs_client_id,
                "client_secret": self._settings.totvs_client_secret,
            },
        )
        resp.raise_for_status()
        return self._store(resp.json())

    def _store(self, payload: dict) -> str:
        self._access_token = payload["access_token"]
        self._refresh_token = payload.get("refresh_token")
        self._expires_at = time.monotonic() + payload.get("expires_in", 3600)
        return self._access_token

    def invalidate(self) -> None:
        self._access_token = None
        self._expires_at = 0.0


class TotvsClient(TotvsPort):
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._token_manager = TokenManager(settings)
        self._client = httpx.AsyncClient(timeout=30.0)

    async def get_products_page(self, page: int, page_size: int) -> TotvsProductPage:
        token = await self._token_manager.get_token(self._client)
        url = f"{self._settings.totvs_base_url}/references"

        resp = await self._client.get(
            url,
            headers={"Authorization": f"Bearer {token}"},
            params={"page": page, "pageSize": page_size},
        )

        if resp.status_code == 401:
            self._token_manager.invalidate()
            token = await self._token_manager.get_token(self._client)
            resp = await self._client.get(
                url,
                headers={"Authorization": f"Bearer {token}"},
                params={"page": page, "pageSize": page_size},
            )

        resp.raise_for_status()
        return TotvsProductPage.model_validate(resp.json())

    async def aclose(self) -> None:
        await self._client.aclose()
