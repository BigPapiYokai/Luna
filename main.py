from bot_config import PERSONALITY
from emotion_system import EmotionSystem
from memory_system import MemorySystem
from llama_interface import LlamaInterface
from utils import simulate_typing
import time

# ------------------------
# Your local GGUF model path
# ------------------------
MODEL_PATH = "C:\\Code\\Luna\\luna-ai-llama2-uncensored.Q4_K_M.gguf"


# Initialize systems
emotion_system = EmotionSystem()
memory_system = MemorySystem()
llama = LlamaInterface(MODEL_PATH)

def build_prompt(user_input, personality, emo_prefix, memory_text):
    traits = personality.get("traits", [])
    traits_str = ", ".join(traits) if traits else "neutral"
    
    return f"""
You are {personality.get('name', 'Luma')}, a chatbot with personality traits: {traits_str}.
Respond {emo_prefix} while keeping the emotional tone consistent.
Use multi-step reasoning when appropriate. Reference conversation history when needed.

Conversation history:
{memory_text}

User: {user_input}
Assistant:"""

def main():
    simulate_typing(f"{PERSONALITY['name']}: Hey — I'm here. Say something, will ya? 😏", PERSONALITY["typing_speed"])

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            simulate_typing(f"{PERSONALITY['name']}: Later, nerd 😘", PERSONALITY["typing_speed"])
            break

        # Update mood
        emotion_system.update_mood(user_input)
        emo_prefix = emotion_system.get_emotional_prefix()
        history_text = memory_system.get_history_text()

        prompt = build_prompt(user_input, PERSONALITY, emo_prefix, history_text)
        reply = llama.generate_response(prompt)

        # Save memory
        memory_system.add_to_memory(user_input, reply)

        # Typing simulation
        delay = 0.5
        time.sleep(delay)
        simulate_typing(f"{PERSONALITY['name']}: {reply}", PERSONALITY["typing_speed"])

if __name__ == "__main__":
    main()
