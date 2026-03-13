from app.database import questions_collection


def update_ability(current_ability, correct):

    if correct:
        current_ability += 0.1
    else:
        current_ability -= 0.1

    current_ability = max(0.1, min(0.9, current_ability))

    return round(current_ability, 2)


from app.database import questions_collection


import random
from app.database import questions_collection


def get_next_question(ability, answered_ids=None):

    if answered_ids is None:
        answered_ids = []

    query = {
        "difficulty": {"$gte": ability - 0.2, "$lte": ability + 0.2},
        "_id": {"$nin": answered_ids}
    }

    questions = list(questions_collection.find(query))

    if not questions:
        questions = list(questions_collection.find({"_id": {"$nin": answered_ids}}))

    if not questions:
        return None

    return random.choice(questions)