import asyncio
import httpx

async def test_api():
    base_url = "https://anshulrathod-vocaria-backend.hf.space"
    
    # Login
    print("Logging in...")
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{base_url}/api/v1/auth/login", json={
            "email": "yuki.007690@gmail.com",
            "password": "Yuki-36790"
        })
        if resp.status_code != 200:
            print(f"Login failed: {resp.status_code} {resp.text}")
            return
            
        token = resp.json().get("access_token")
        print(f"Logged in, token: {token[:10]}...")
        
        # Get plans
        print("Fetching /api/v1/plans/current...")
        resp2 = await client.get(f"{base_url}/api/v1/plans/current", headers={
            "Authorization": f"Bearer {token}"
        })
        print(f"Plans response: {resp2.status_code}")
        print(resp2.text)

asyncio.run(test_api())
