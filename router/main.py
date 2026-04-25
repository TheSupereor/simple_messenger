from fastapi import FastAPI, Request
from adapters.telegram import TelegramAdapter
import httpx
import os

app = FastAPI()
adapter = TelegramAdapter(os.getenv("TELEGRAM_BOT_TOKEN"))
AGENT_URL = os.getenv("AI_AGENT_URL", "http://localhost:8001/message")

@app.post("/webhook/telegram")
async def telegram_webhook(request: Request):
    body = await request.json()
    msg = adapter.parse_incoming(body)

    async with httpx.AsyncClient() as client:
        resp = await client.post(AGENT_URL, json=msg.dict())
        resp.raise_for_status()
        reply_data = resp.json()
        reply_text = reply_data["text"]

    await adapter.send_message(msg.conversation_id, reply_text)

    return {"status": "ok"}