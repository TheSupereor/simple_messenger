import httpx

class OllamaClient:
    def __init__(self, base_url="http://localhost:11434", model="llama3.2:1b"):
        self.base = base_url
        self.model = model

    async def generate(self, prompt: str) -> str:
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{self.base}/api/generate",
                json={"model": self.model, "prompt": prompt, "stream": False},
                timeout=30.0
            )
            data = resp.json()
            return data["response"]