from collections import defaultdict
from typing import List, Dict

class InMemoryContextStore:
    def __init__(self, max_messages=20):
        self.history: Dict[str, List[Dict[str, str]]] = defaultdict(list)
        self.max = max_messages

    def add_message(self, conv_id: str, role: str, content: str):
        self.history[conv_id].append({"role": role, "content": content})
        if len(self.history[conv_id]) > self.max:
            self.history[conv_id] = self.history[conv_id][-self.max:]

    def get_history(self, conv_id: str) -> str:
        msgs = self.history[conv_id]
        return "\n".join([f"{m['role']}: {m['content']}" for m in msgs])