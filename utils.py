import time
import random
from textblob import TextBlob
from rich.console import Console

console = Console()

def simulate_typing(text, typing_speed=0.02, jitter=0.2):
    """
    Human-like typing output using rich console.
    typing_speed: seconds per character baseline
    jitter: randomness multiplier for natural variation
    """
    # Slight pre-typing pause to simulate 'thinking'
    pre = random.uniform(0.05, 0.4)
    time.sleep(pre)
    for char in text:
        console.print(char, end="", style="bold cyan")
        time.sleep(typing_speed * random.uniform(1.0 - jitter, 1.0 + jitter))
    print()

def detect_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0.25:
        return "positive"
    elif polarity < -0.25:
        return "negative"
    else:
        return "neutral"
