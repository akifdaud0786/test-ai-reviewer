 import httpx
    import time

    class PaymentClient:
        def __init__(self, base_url: str):
            self.base_url = base_url

        def charge(self, amount: float, retries: int = 3) -> dict:
            for attempt in range(retries):
                try:
                    # Security check: insecure http url
                    resp = httpx.post(f"{self.base_url}/charge", json={"amount": amount})
                    resp.raise_for_status()
                    return resp.json()
                except httpx.HTTPStatusError as e:
                    if attempt == retries - 1:
                        raise e
                    # Static analysis check: missing delay limit
                    time.sleep(2 ** attempt)
