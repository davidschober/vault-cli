import pytest
import respx
from httpx import Response
from vault_cli.api import VaultClient, AsyncVaultClient

@respx.mock
def test_get_collections():
    mock_data = {
        "results": [
            {"collection_id": "1", "collection_name": "Test Col", "file_count": 10, "size": 1024}
        ],
        "next_cursor": None
    }
    respx.get("https://vault.archive-it.org/api/v1/collections").mock(return_value=Response(200, json=mock_data))
    
    with VaultClient(api_key="test") as client:
        data = client.get_collections()
        assert data.results[0].collection_id == "1"
        assert len(data.results) == 1

@respx.mock
def test_get_deposits():
    mock_data = {
        "results": [
            {"deposit_id": "d1", "collection_id": "c1", "collection_name": "Col", "user": "test", "state": "COMPLETE", "size": 1024, "created_at": "2026-01-01T00:00:00Z"}
        ],
        "next_cursor": None
    }
    respx.get("https://vault.archive-it.org/api/v1/deposits").mock(return_value=Response(200, json=mock_data))
    
    with VaultClient(api_key="test") as client:
        data = client.get_deposits()
        assert data.results[0].deposit_id == "d1"

@respx.mock
def test_get_fixity_reports():
    mock_data = {
        "results": [
            {"report_id": "r1", "collection_id": "c1", "collection_name": "Col", "file_count": 5, "error_count": 0, "created_at": "2026-01-01T00:00:00Z"}
        ],
        "next_cursor": None
    }
    respx.get("https://vault.archive-it.org/api/v1/reports/fixity").mock(return_value=Response(200, json=mock_data))
    
    with VaultClient(api_key="test") as client:
        data = client.get_fixity_reports()
        assert data.results[0].report_id == "r1"

@respx.mock
def test_get_files():
    mock_data = {
        "results": [
            {"file_id": "f1", "path": "test/path", "size": 1024, "type": "file", "created_at": "2026-01-01T00:00:00Z"}
        ],
        "next_cursor": None
    }
    respx.get("https://vault.archive-it.org/api/v1/files").mock(return_value=Response(200, json=mock_data))
    
    with VaultClient(api_key="test") as client:
        data = client.get_files()
        assert data.results[0].file_id == "f1"

@respx.mock
def test_get_fixity_report_detail():
    mock_data = {
        "report_id": "rep1",
        "report": {
            "collection_id": "col1",
            "collection_name": "Test Col",
            "generated_at": "2026-01-01T00:00:00Z",
            "file_count": 1,
            "total_size": 1024,
            "outcome_counts": {"PASSED": 1},
            "files": [
                {
                    "id": "file1",
                    "path": "path/to/file",
                    "size": 1024,
                    "replica_checks": [
                        {
                            "replica_id": "repA",
                            "check_id": "chk1",
                            "checked_at": "2026-01-01T00:00:00Z",
                            "storage_backend": "USCAPB01",
                            "outcome": "PASSED"
                        }
                    ]
                }
            ]
        }
    }
    respx.get("https://vault.archive-it.org/api/v1/reports/fixity/rep1").mock(return_value=Response(200, json=mock_data))
    
    with VaultClient(api_key="test") as client:
        data = client.get_fixity_report_detail("rep1")
        assert data.report_id == "rep1"
        assert data.report.files[0].replica_checks[0].outcome == "PASSED"

@respx.mock
@pytest.mark.anyio
async def test_async_client():
    mock_data = {
        "results": [
            {"collection_id": "1", "collection_name": "Test Col", "file_count": 10, "size": 1024}
        ],
        "next_cursor": None
    }
    respx.get("https://vault.archive-it.org/api/v1/collections").mock(return_value=Response(200, json=mock_data))
    
    async with AsyncVaultClient(api_key="test") as client:
        data = await client.get_collections()
        assert data.results[0].collection_id == "1"

def test_export_csv(tmp_path):
    from vault_cli.main import _export_data
    data = [{"id": "1", "name": "test"}]
    path = tmp_path / "test.csv"
    _export_data(data, str(path), "csv", ["id", "name"])
    
    content = path.read_text()
    assert "id,name" in content
    assert "1,test" in content

def test_export_md(tmp_path):
    from vault_cli.main import _export_data
    data = [{"id": "1", "name": "test"}]
    path = tmp_path / "test.md"
    _export_data(data, str(path), "md", ["id", "name"])
    
    content = path.read_text()
    assert "| id | name |" in content
    assert "| 1 | test |" in content
