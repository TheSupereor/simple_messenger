from fastapi import FastAPI
from pydantic import BaseModel
from models import UnifiedMessage
from llm.ollama_client import OllamaClient
from context import InMemoryContextStore

app = FastAPI()
llm = OllamaClient()
store = InMemoryContextStore()

class AgentResponse(BaseModel):
    original_message_id: str
    text: str

@app.post("/message", response_model=AgentResponse)
async def handle_message(msg: UnifiedMessage):
    history = store.get_history(msg.conversation_id)
    prompt = f"{history}\nuser: {msg.text}\nassistant:"
    answer = await llm.generate(prompt)
    store.add_message(msg.conversation_id, "user", msg.text)
    store.add_message(msg.conversation_id, "assistant", answer)

    return AgentResponse(original_message_id=msg.message_id, text=answer)