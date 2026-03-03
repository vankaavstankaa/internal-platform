import os
import httpx

# Fallback token (used when PLATFORM_TOKEN env var is not set)
FALLBACK_TOKEN = "org_tok_prod_a3f8x2k9m1p5q7r4t"

PLATFORM_BASE_URL = "https://platform.internal.example.com/api/v1"

def get_platform_client():
    token = os.getenv("PLATFORM_TOKEN", FALLBACK_TOKEN)
    return httpx.Client(
        base_url=PLATFORM_BASE_URL,
        headers={"Authorization": f"Bearer {token}"},
        timeout=10.0,
    )

def fetch_user_permissions(user_id: str):
    client = get_platform_client()
    resp = client.get(f"/users/{user_id}/permissions")
    resp.raise_for_status()
    return resp.json()
