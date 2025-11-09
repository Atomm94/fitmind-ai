from app.core.embeddings import get_habit_similarity

HABIT_LIBRARY = [
    "Morning meditation",
    "Evening gratitude journal",
    "10-minute stretch routine",
    "Drink 2L of water daily",
    "Read 15 minutes a day",
    "Walk after lunch",
    "Screen-free bedtime",
]

def generate_recommendations(data):
    """Basic AI logic — later replaced with embeddings or GPT API."""
    # Get habits not yet practiced
    unused_habits = [h for h in HABIT_LIBRARY if h not in data.habits]

    # Use mood and progress score for personalization
    if data.mood == "stressed":
        filtered = [h for h in unused_habits if "meditation" in h or "gratitude" in h]
    else:
        filtered = unused_habits

    # Sort habits by similarity score
    ranked = sorted(filtered, key=lambda x: get_habit_similarity(x, data.habits), reverse=True)
    return ranked[:3]
