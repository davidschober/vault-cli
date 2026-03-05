import asyncio
from vault_cli import VaultClient, AsyncVaultClient

# Sync Example
def run_sync():
    print("--- Sync Example ---")
    with VaultClient() as client:
        try:
            collections = client.get_collections(limit=5)
            for col in collections.results:
                print(f"Collection: {col.collection_name} (ID: {col.collection_id})")
        except Exception as e:
            print(f"Error: {e}")

# Async Example
async def run_async():
    print("\n--- Async Example ---")
    async with AsyncVaultClient() as client:
        try:
            deposits = await client.get_deposits(limit=5)
            for dep in deposits.results:
                print(f"Deposit: {dep.deposit_id} - {dep.state}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    run_sync()
    asyncio.run(run_async())
