import asyncio

import httpx
from config import settings
from models import UserResponse

BASE = settings.json_api


async def fetch_user(client: httpx.AsyncClient, user_id: int) -> dict:
    response = await client.get(f"{BASE}/users/{user_id}")
    response.raise_for_status()
    user = UserResponse.model_validate(response.json())

    return user.model_dump(
        include={"name", "email"},
    )


async def fetch_users(client: httpx.AsyncClient, user_ids: list[int]) -> list[dict]:
    tasks = [client.get(f"{BASE}/users/{i}") for i in user_ids]
    responses = await asyncio.gather(*tasks)
    return [r.json() for r in responses]


async def main():
    async with httpx.AsyncClient(timeout=5.0) as client:
        results = await asyncio.gather(
            fetch_user(client, 1),
            fetch_users(client, [2, 3, 4, 5]),
        )
        print(results)


if __name__ == "__main__":
    asyncio.run(main())
