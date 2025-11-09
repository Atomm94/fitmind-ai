from fastapi import APIRouter
from pydantic import BaseModel
from app.core.ai_engine import generate_recommendations

router = APIRouter(prefix="/recommend", tags=["recommend"])

class UserHabitsInput(BaseModel):
    user_id: int
    habits: list[str]
    progress_score: float  # Average completion %
    mood: str | None = None

@router.post("/")
async def recommend_habits(data: UserHabitsInput):
    recommendations = generate_recommendations(data)
    return {"user_id": data.user_id, "recommendations": recommendations}
