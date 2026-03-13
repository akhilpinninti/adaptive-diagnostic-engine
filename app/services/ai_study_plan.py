def generate_study_plan(ability_score, weak_topics):

    topics = ", ".join(set(weak_topics))

    plan = f"""
Personalized Study Plan

Current Ability Score: {ability_score}

Weak Areas Identified:
{topics}

Recommended Steps:

1. Review the fundamental concepts of the weak topics.
2. Practice medium difficulty problems in those areas.
3. Take timed practice tests to improve accuracy and speed.
4. Revisit mistakes and understand why they occurred.

Goal:
Improve conceptual understanding and increase your ability score in future assessments.
"""

    return plan