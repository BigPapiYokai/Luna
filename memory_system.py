import json
import os
from datetime import datetime

MEMORY_FILE = "chat_memory.json"
MAX_MEMORY = 200  # maximum entries to store

class MemorySystem:
    """
    Long-term memory system:
      - stores conversational exchanges with timestamps
      - can summarize or return relevant snippets (currently returns history text)
      - keeps memory bounded
    """
    def __init__(self):
        self.history = self.load_memory()

    def load_memory(self):
        if os.path.exists(MEMORY_FILE):
            try:
                with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def save_memory(self):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.history, f, indent=2)

    def add_to_memory(self, user_input, bot_response, tags=None):
        entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "user": user_input,
            "bot": bot_response,
            "tags": tags or []
        }
        self.history.append(entry)
        # trim memory if too large
        if len(self.history) > MAX_MEMORY:
            self.history = self.history[-MAX_MEMORY:]
        self.save_memory()

    def get_history_text(self, max_entries=20):
        # return the last N exchanges as a compact single-line history
        last = self.history[-max_entries:]
        pieces = []
        for e in last:
            user = e.get("user", "").replace("\n", " ")
            bot = e.get("bot", "").replace("\n", " ")
            pieces.append(f"User: {user} | Bot: {bot}")
        return " || ".join(pieces)

    def clear_memory(self):
        self.history = []
        self.save_memory()
