import time
import requests

start = time.time()
try:
    resp = requests.post(
        "http://localhost:8000/api/v1/generation/",
        json={"text": "Hello world, this is a test from python scripts checking background task blocking behavior.", "model": "kokoro-82m"},
        headers={"Authorization": "Bearer TEST", "X-API-Key": "test"} # Assuming some auth
    )
    print("Status:", resp.status_code)
    print("Response time:", time.time() - start)
except Exception as e:
    print("Error:", e, "Time:", time.time() - start)
