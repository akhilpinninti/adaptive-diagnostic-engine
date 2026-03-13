# AI-Driven Adaptive Diagnostic Engine

## Repository Information

This repository is hosted on my personal GitHub account and submitted as part of the internship assignment.

All development and commits were performed by me for this project.


## Project Overview

This project implements an **AI-driven adaptive diagnostic testing engine** similar to GRE-style assessments.
The system dynamically adjusts question difficulty based on the student's performance and generates a **personalized study plan** at the end of the test.

The backend is built using **FastAPI**, with **MongoDB Atlas** used as the question database. The system tracks the user's session, updates an ability score based on answers, and selects the next question accordingly.

---

# Key Features

* Adaptive question selection based on user ability
* Dynamic ability score updates
* Session-based diagnostic testing
* MongoDB question bank
* Prevention of repeated questions during a session
* Personalized study plan generation
* REST API with automatic Swagger documentation

---

# Technology Stack

| Component         | Technology                 |
| ----------------- | -------------------------- |
| Backend Framework | FastAPI                    |
| Database          | MongoDB Atlas              |
| Language          | Python                     |
| API Documentation | Swagger (FastAPI built-in) |
| Data Validation   | Pydantic                   |

---

# Project Architecture

```
User
  ↓
FastAPI Backend
  ↓
Adaptive Engine
  ↓
MongoDB Question Bank
  ↓
Performance Analysis
  ↓
Study Plan Generator
```

---

# Folder Structure

```
adaptive-diagnostic-engine
│
├── app
│   ├── routes
│   │   └── sessions.py
│   │
│   ├── services
│   │   ├── adaptive_engine.py
│   │   └── ai_study_plan.py
│   │
│   ├── database.py
│   ├── models.py
│   └── main.py
│
├── seed_questions.py
├── test_db.py
├── requirements.txt
├── README.md
└── .env
```

---

# Setup Instructions

## 1. Clone the Repository

```
git clone <your-repository-link>
cd adaptive-diagnostic-engine
```

---

## 2. Create Virtual Environment

```
python -m venv venv
```

Activate it:

Windows

```
venv\Scripts\activate
```

Mac/Linux

```
source venv/bin/activate
```

---

## 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file:

```
MONGO_URI=your_mongodb_connection_string
```

---

## 5. Seed the Database

```
python seed_questions.py
```

This inserts **20 GRE-style questions** into the MongoDB database.

---

## 6. Run the Server

```
uvicorn app.main:app --reload
```

---

## 7. Open API Documentation

Open the FastAPI Swagger interface:

```
http://127.0.0.1:8000/docs
```

This interface allows evaluators to test all APIs easily.

---

# API Endpoints

## Start Test Session

```
POST /start-session
```

Creates a new diagnostic session and returns the first question.

Example Response:

```
{
  "session_id": "...",
  "question": {...}
}
```

---

## Submit Answer

```
POST /submit-answer
```

Input:

```
{
 "session_id": "...",
 "answer": "2"
}
```

The system:

* checks correctness
* updates ability score
* returns the next question

---

## Generate Study Plan

```
GET /study-plan
```

Example:

```
/study-plan?session_id=abc123
```

Returns a personalized study recommendation based on performance.

---

# Adaptive Algorithm

The diagnostic engine maintains an **ability score** that represents the user's skill level.

Initial ability score:

```
0.5
```

Update rule:

```
Correct answer   → ability + 0.1
Incorrect answer → ability − 0.1
```

Ability is clamped between:

```
0.1 ≤ ability ≤ 0.9
```

The next question is selected from the database with difficulty close to the current ability score.

Questions already answered during the session are excluded to prevent repetition.

---

# Test Flow

```
Start Session
     ↓
Question 1
     ↓
Submit Answer
     ↓
Ability Updated
     ↓
Next Question Selected
     ↓
Repeat for 10 Questions
     ↓
Test Completed
     ↓
Study Plan Generated
```

---

# Question Pool Design

The system uses **20 questions** across multiple topics:

* Arithmetic
* Algebra
* Geometry
* Calculus
* Probability
* Statistics

In real production adaptive systems, the question bank would contain **hundreds or thousands of questions** to improve difficulty distribution and reduce repetition.

---

# AI-Generated Study Plan

After the test is completed, the system analyzes:

* ability score
* topics encountered
* answered question history

Based on this information, the engine generates a **personalized study plan** highlighting areas where the user should focus their preparation.

---

# API Documentation

The backend exposes REST APIs built using FastAPI. These APIs manage diagnostic sessions, adaptive question selection, and study plan generation.

The APIs can be tested using the automatically generated Swagger interface:

http://127.0.0.1:8000/docs

---

## 1. Start Diagnostic Session

**Endpoint**

POST /start-session

**Description**

Creates a new diagnostic test session and returns the first question based on the initial ability score.

**Example Response**

{
  "session_id": "293051f8-f7f5-4be2-af09-370ad0c7595c",
  "question": {
    "_id": "...",
    "question": "Solve for x: 2x + 3 = 7",
    "options": ["1","2","3","4"],
    "difficulty": 0.4
  }
}

---

## 2. Submit Answer

**Endpoint**

POST /submit-answer

**Description**

Submits the user's answer for the current question.  
The system evaluates the answer, updates the ability score, and returns the next question.

**Request Body**

{
  "session_id": "293051f8-f7f5-4be2-af09-370ad0c7595c",
  "answer": "2"
}

**Example Response**

{
  "correct": true,
  "new_ability": 0.6,
  "next_question": {
    "_id": "...",
    "question": "What is the derivative of x²?",
    "options": ["2x","x","x²","1"],
    "difficulty": 0.6
  }
}

---

## 3. Generate Study Plan

**Endpoint**

GET /study-plan

**Description**

Generates a personalized study plan based on the user's performance in the diagnostic session.

**Example Request**

GET /study-plan?session_id=293051f8-f7f5-4be2-af09-370ad0c7595c

**Example Response**

{
  "ability_score": 0.6,
  "weak_topics": ["Algebra", "Calculus"],
  "study_plan": "Review algebra equations and practice calculus derivatives..."
}
# Repository Information

This repository is hosted on my **personal GitHub account** and submitted as part of the internship assignment.

All development and commits were performed by me for this project.

---

# Future Improvements

Potential improvements include:

* Larger question bank
* Improved difficulty calibration
* Integration with a frontend interface
* Real LLM integration for richer study plan generation
* More advanced adaptive algorithms

---

## Question Pool Design Note

For demonstration purposes, the database is seeded with 20 questions across different topics and difficulty levels.

In a production adaptive testing system, the question pool would typically contain hundreds or thousands of questions. A larger pool ensures:

- Better coverage of difficulty levels
- Reduced repetition of questions
- More accurate adaptive assessment

If multiple questions share the same difficulty range, the system randomly selects one that has not been previously asked during the session.


# Conclusion

This project demonstrates how adaptive assessment systems can dynamically adjust difficulty and provide learning insights. The architecture is designed to be modular, scalable, and easy to extend with additional AI capabilities.

---
