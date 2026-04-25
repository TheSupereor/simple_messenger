import httpx
from ..models import UnifiedMessage

class TelegramAdapter:
    def __init__(self, token: str):
        self.token = token
        self.base = f"https://api.telegram.org/bot{token}"

    def parse_incoming(self, body: dict) -> UnifiedMessage:
        msg = body["message"]
        return UnifiedMessage(
            message_id=str(msg["message_id"]),
            provider="telegram",
            sender_id=str(msg["chat"]["id"]),
            text=msg.get("text", ""),
            conversation_id=str(msg["chat"]["id"])  
        )

    async def send_message(self, chat_id: str, text: str):
        async with httpx.AsyncClient() as client:
            await client.post(
                f"{self.base}/sendMessage",
                json={"chat_id": chat_id, "text": text}
            )