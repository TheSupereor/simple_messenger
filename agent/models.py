from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UnifiedMessage(BaseModel):
    message_id: str
    provider: str                
    sender_id: str
    text: str
    timestamp: datetime = datetime.utcnow()
    conversation_id: Optional[str] = None  