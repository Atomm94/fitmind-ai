from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def get_habit_similarity(habit: str, existing_habits: list[str]) -> float:
    if not existing_habits:
        return 0.5
    embeddings_existing = model.encode(existing_habits, convert_to_tensor=True)
    embedding_new = model.encode(habit, convert_to_tensor=True)
    similarity = util.cos_sim(embedding_new, embeddings_existing).mean().item()
    return similarity
