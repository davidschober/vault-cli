import httpx
from .auth import settings
from . import models
from typing import Optional, List, TypeVar, Type, Any

T = TypeVar("T")

class VaultAPIError(Exception):
    """Exception raised for Vault API errors."""
    pass

class VaultClient:
    def __init__(self, api_key: str = None, base_url: str = None):
        self.api_key = api_key or settings.vault_api_key
        self.base_url = base_url or settings.vault_api_url
        self.client = httpx.Client(
            base_url=self.base_url,
            headers={"X-API-Key": self.api_key}
        )

    def get_collections(self, limit: int = None, cursor: str = None) -> models.CollectionList:
        params = {}
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        
        response = self.client.get("/collections", params=params)
        response.raise_for_status()
        return models.CollectionList.model_validate(response.json())

    def get_deposits(self, limit: int = None, cursor: str = None) -> models.DepositList:
        params = {}
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        
        response = self.client.get("/deposits", params=params)
        response.raise_for_status()
        return models.DepositList.model_validate(response.json())

    def get_fixity_reports(self, collection_id: str = None, limit: int = None, cursor: str = None) -> models.FixityReportList:
        params = {}
        if collection_id:
            params["collection_id"] = collection_id
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        
        response = self.client.get("/reports/fixity", params=params)
        response.raise_for_status()
        return models.FixityReportList.model_validate(response.json())

    def get_files(self, collection_id: str = None, deposit_id: str = None, limit: int = None, cursor: str = None) -> models.FileList:
        params = {}
        if collection_id:
            params["collection_id"] = collection_id
        if deposit_id:
            params["deposit_id"] = deposit_id
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        
        response = self.client.get("/files", params=params)
        response.raise_for_status()
        return models.FileList.model_validate(response.json())

    def get_fixity_report_detail(self, report_id: str) -> models.FixityDetailResponse:
        response = self.client.get(f"/reports/fixity/{report_id}")
        response.raise_for_status()
        return models.FixityDetailResponse.model_validate(response.json())

    def close(self):
        self.client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

class AsyncVaultClient:
    def __init__(self, api_key: str = None, base_url: str = None):
        self.api_key = api_key or settings.vault_api_key
        self.base_url = base_url or settings.vault_api_url
        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={"X-API-Key": self.api_key}
        )

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()

    async def get_collections(self, limit: int = None, cursor: str = None) -> models.CollectionList:
        params = {}
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        
        response = await self.client.get("/collections", params=params)
        response.raise_for_status()
        return models.CollectionList.model_validate(response.json())

    async def get_deposits(self, limit: int = None, cursor: str = None) -> models.DepositList:
        params = {}
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        
        response = await self.client.get("/deposits", params=params)
        response.raise_for_status()
        return models.DepositList.model_validate(response.json())

    async def get_fixity_reports(self, collection_id: str = None, limit: int = None, cursor: str = None) -> models.FixityReportList:
        params = {}
        if collection_id:
            params["collection_id"] = collection_id
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        
        response = await self.client.get("/reports/fixity", params=params)
        response.raise_for_status()
        return models.FixityReportList.model_validate(response.json())

    async def get_files(self, collection_id: str = None, deposit_id: str = None, limit: int = None, cursor: str = None) -> models.FileList:
        params = {}
        if collection_id:
            params["collection_id"] = collection_id
        if deposit_id:
            params["deposit_id"] = deposit_id
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        
        response = await self.client.get("/files", params=params)
        response.raise_for_status()
        return models.FileList.model_validate(response.json())

    async def get_fixity_report_detail(self, report_id: str) -> models.FixityDetailResponse:
        response = await self.client.get(f"/reports/fixity/{report_id}")
        response.raise_for_status()
        return models.FixityDetailResponse.model_validate(response.json())

    async def close(self):
        await self.client.aclose()
