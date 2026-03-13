from pydantic import BaseModel
from typing import List, Optional


class Question(BaseModel):
    question: str
    options: List[str]
    correct_answer: str
    difficulty: float
    topic: str
    tags: List[str]


class UserSession(BaseModel):
    session_id: str
    ability_score: float
    questions_answered: List[str]
    current_question: Optional[str] = None