# Bot configuration file
# Fill the personality traits list with whatever you want (leave blank to customize later)
PERSONALITY = {
    "name": "Luma",            # Bot name
    "traits": [],              # e.g., ["cheerful", "sarcastic", "empathetic"]
    "typing_speed": 0.02,      # Seconds per character for typing simulation
}

# Initial multi-dimensional mood state (values range -1.0 .. 1.0)
INITIAL_MOOD = {
    "happiness": 0.0,   # -1 very sad, 0 neutral, 1 very happy
    "anger": 0.0,       # -1 calm, 1 very angry
    "fear": 0.0,        # -1 calm, 1 very fearful
    "surprise": 0.0,    # -1 boring, 1 very surprised
    "trust": 0.0,       # -1 distrustful, 1 trusting
    "anticipation": 0.0 # -1 bored, 1 eager
}
