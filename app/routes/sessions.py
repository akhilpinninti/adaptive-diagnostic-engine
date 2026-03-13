from fastapi import APIRouter, Body
from uuid import uuid4
from bson import ObjectId

from app.database import sessions_collection, questions_collection
from app.services.adaptive_engine import get_next_question, update_ability
from app.services.ai_study_plan import generate_study_plan

router = APIRouter()


@router.post("/start-session")
def start_session():

    session_id = str(uuid4())
    ability = 0.5

    question = get_next_question(ability, [])

    if not question:
        return {"error": "No questions available"}

    question["_id"] = str(question["_id"])

    # Hide correct answer
    question.pop("correct_answer", None)

    session = {
        "session_id": session_id,
        "ability_score": ability,
        "questions_answered": [],
        "current_question": question["_id"]
    }

    sessions_collection.insert_one(session)

    return {
        "session_id": session_id,
        "question": question
    }


@router.post("/submit-answer")
def submit_answer(session_id: str = Body(...), answer: str = Body(...)):

    session = sessions_collection.find_one({"session_id": session_id})

    if not session:
        return {"error": "Session not found"}

    current_question_id = session["current_question"]

    answered_questions = session["questions_answered"]
    answered_questions.append(current_question_id)

    question = questions_collection.find_one({"_id": ObjectId(current_question_id)})

    correct = answer == question["correct_answer"]

    ability = update_ability(session["ability_score"], correct)

    # stop test after 10 questions
    if len(answered_questions) >= 10:

        sessions_collection.update_one(
            {"session_id": session_id},
            {
                "$set": {
                    "ability_score": ability,
                    "questions_answered": answered_questions
                }
            }
        )

        return {
            "message": "Test completed",
            "final_ability": ability
        }

    # get next question excluding answered ones
    next_question = get_next_question(ability, answered_questions)

    if not next_question:
        return {"message": "No more questions available"}

    next_question["_id"] = str(next_question["_id"])

    # Hide correct answer
    next_question.pop("correct_answer", None)

    sessions_collection.update_one(
        {"session_id": session_id},
        {
            "$set": {
                "ability_score": ability,
                "current_question": next_question["_id"],
                "questions_answered": answered_questions
            }
        }
    )

    return {
        "correct": correct,
        "new_ability": ability,
        "next_question": next_question
    }


@router.get("/study-plan")
def get_study_plan(session_id: str):

    session = sessions_collection.find_one({"session_id": session_id})

    if not session:
        return {"error": "Session not found"}

    ability = session["ability_score"]

    weak_topics = []

    for q_id in session["questions_answered"]:
        question = questions_collection.find_one({"_id": ObjectId(q_id)})
        weak_topics.append(question["topic"])

    plan = generate_study_plan(ability, weak_topics)

    return {
        "ability_score": ability,
        "weak_topics": weak_topics,
        "study_plan": plan
    }