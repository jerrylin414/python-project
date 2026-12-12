from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter()

class MealCreate(BaseModel):
    name: str = Field(min_length=1)
    calories: int = Field(gt=0)
    protein: float = Field(ge=0)

meals = []

@router.get("/")
def root():
    return {"message": "Hello World"}

@router.get("/meals")
@router.get("/meals/{meal_id}")
def get_meal(meal_id: int | None = None):
    if meal_id is None:
        return meals
    for meal in meals:
        if meal["id"] == meal_id:
            return meal
    return meals

@router.post("/meals", status_code=201)
def create_meal(meal: MealCreate):
    meal_data = {"id": len(meals) + 1, **meal.model_dump()}
    meals.append(meal_data)
    return meal_data