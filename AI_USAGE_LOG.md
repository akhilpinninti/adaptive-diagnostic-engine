# AI Usage Log

## Overview

During the development of this assignment, AI tools (primarily ChatGPT) were used as a learning and productivity assistant. AI helped accelerate development by assisting with debugging, concept clarification, and documentation formatting.

The final architecture, system integration, and testing were implemented manually.

---

## How AI Was Used

AI assistance was used in the following areas:

### 1. FastAPI Backend Structure

AI helped clarify how to organize a FastAPI project using a modular structure with separate folders for routes, services, and database access.

### 2. Debugging and Error Resolution

AI assisted in diagnosing and resolving development issues such as:

* MongoDB connection setup
* ObjectId serialization errors in FastAPI responses
* Import and module structure issues
* Request validation and endpoint debugging

### 3. Adaptive Algorithm Design

AI was used to discuss and refine the adaptive testing logic, including:

* Updating the user's ability score based on answers
* Selecting the next question based on difficulty
* Avoiding repeated questions in a session
* Maintaining session state across multiple requests

### 4. Generating Sample Questions

AI helped generate example GRE-style questions across multiple topics such as:

* Arithmetic
* Algebra
* Geometry
* Calculus
* Probability

These questions were manually reviewed and selected before being added to the database.

### 5. Documentation Assistance

AI was used to improve the structure and formatting of documentation such as the README file and this AI usage log.

---

## Challenges AI Could Not Solve Directly

Some implementation details required manual experimentation and debugging, including:

* Handling repeated questions in the adaptive question selection logic
* Designing MongoDB queries that exclude previously answered questions
* Managing session state and ability score updates correctly across API calls
* Testing the adaptive flow through multiple API requests

These challenges were solved through manual testing and code refinement.

---

## Summary

AI tools were used responsibly to assist with learning, debugging, and improving development efficiency. The overall system architecture, coding decisions, and final implementation were completed manually by the developer.
