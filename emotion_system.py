import json
import os
from textblob import TextBlob

MOOD_FILE = "mood.json"

class EmotionSystem:
    def __init__(self):
        self.mood = self.load_mood()

    def load_mood(self):
        if os.path.exists(MOOD_FILE):
            with open(MOOD_FILE, "r") as f:
                return json.load(f)
        # Default starting mood if file doesn’t exist
        return {
            "happiness": 0.0,
            "anger": 0.0,
            "fear": 0.0,
            "surprise": 0.0
        }

    def save_mood(self):
        with open(MOOD_FILE, "w") as f:
            json.dump(self.mood, f)

    def update_mood(self, user_input):
        sentiment = TextBlob(user_input).sentiment.polarity

        # Positive user messages: make bot happier + remove fear a bit
        if sentiment > 0.2:
            self.mood["happiness"] = min(self.mood["happiness"] + 0.1, 1.0)
            self.mood["fear"] = max(self.mood["fear"] - 0.05, -1.0)

        # Negative user messages: increase anger + lower happiness
        elif sentiment < -0.2:
            self.mood["happiness"] = max(self.mood["happiness"] - 0.1, -1.0)
            self.mood["anger"] = min(self.mood["anger"] + 0.1, 1.0)

        # Neutral messages → moods slightly cool down toward neutral
        else:
            for k in self.mood:
                self.mood[k] *= 0.95

        self.save_mood()

    def get_emotional_prefix(self):
        happiness = self.mood.get("happiness", 0)
        anger = self.mood.get("anger", 0)
        fear = self.mood.get("fear", 0)
        surprise = self.mood.get("surprise", 0)

        # Behavior mapping
        if happiness > 0.5:
            return "cheerfully"
        if anger > 0.5:
            return "angrily"
        if fear > 0.5:
            return "hesitantly"
        if surprise > 0.5:
            return "excitedly"
        
        return "calmly"
