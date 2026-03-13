from app.database import questions_collection


# remove all existing questions first
questions_collection.delete_many({})


questions = [

{
"question": "What is 8 + 7?",
"options": ["13","14","15","16"],
"correct_answer": "15",
"difficulty": 0.1,
"topic": "Arithmetic",
"tags": ["addition"]
},

{
"question": "What is 12 × 8?",
"options": ["86","96","102","108"],
"correct_answer": "96",
"difficulty": 0.2,
"topic": "Arithmetic",
"tags": ["multiplication"]
},

{
"question": "What is 144 ÷ 12?",
"options": ["10","11","12","13"],
"correct_answer": "12",
"difficulty": 0.2,
"topic": "Arithmetic",
"tags": ["division"]
},

{
"question": "What is 25% of 200?",
"options": ["25","40","50","75"],
"correct_answer": "50",
"difficulty": 0.3,
"topic": "Arithmetic",
"tags": ["percentage"]
},

{
"question": "Solve for x: 2x + 3 = 7",
"options": ["1","2","3","4"],
"correct_answer": "2",
"difficulty": 0.4,
"topic": "Algebra",
"tags": ["equation"]
},

{
"question": "Solve for x: 3x = 15",
"options": ["3","4","5","6"],
"correct_answer": "5",
"difficulty": 0.3,
"topic": "Algebra",
"tags": ["equation"]
},

{
"question": "What is x if x + 9 = 14?",
"options": ["3","4","5","6"],
"correct_answer": "5",
"difficulty": 0.3,
"topic": "Algebra",
"tags": ["equation"]
},

{
"question": "What is (x + 2)(x + 3)?",
"options": ["x²+5x+6","x²+6x+6","x²+4x+5","x²+3x+2"],
"correct_answer": "x²+5x+6",
"difficulty": 0.6,
"topic": "Algebra",
"tags": ["expansion"]
},

{
"question": "Area of a circle formula?",
"options": ["πr²","2πr","πd","r²"],
"correct_answer": "πr²",
"difficulty": 0.5,
"topic": "Geometry",
"tags": ["circle"]
},

{
"question": "What is the perimeter of a square with side 5?",
"options": ["15","20","25","30"],
"correct_answer": "20",
"difficulty": 0.3,
"topic": "Geometry",
"tags": ["square"]
},

{
"question": "How many degrees are in a triangle?",
"options": ["90","120","180","360"],
"correct_answer": "180",
"difficulty": 0.2,
"topic": "Geometry",
"tags": ["triangle"]
},

{
"question": "Area of a rectangle with length 8 and width 5?",
"options": ["30","35","40","45"],
"correct_answer": "40",
"difficulty": 0.3,
"topic": "Geometry",
"tags": ["rectangle"]
},

{
"question": "What is the derivative of x²?",
"options": ["2x","x","x²","1"],
"correct_answer": "2x",
"difficulty": 0.6,
"topic": "Calculus",
"tags": ["derivative"]
},

{
"question": "Derivative of 5x?",
"options": ["5","x","5x","1"],
"correct_answer": "5",
"difficulty": 0.5,
"topic": "Calculus",
"tags": ["derivative"]
},

{
"question": "Derivative of a constant?",
"options": ["0","1","constant","x"],
"correct_answer": "0",
"difficulty": 0.5,
"topic": "Calculus",
"tags": ["derivative"]
},

{
"question": "Integral of 1 dx?",
"options": ["x","1","x²","0"],
"correct_answer": "x",
"difficulty": 0.7,
"topic": "Calculus",
"tags": ["integral"]
},

{
"question": "Probability of heads in a fair coin?",
"options": ["1/4","1/3","1/2","3/4"],
"correct_answer": "1/2",
"difficulty": 0.2,
"topic": "Probability",
"tags": ["basic"]
},

{
"question": "Probability of rolling a 6 on a die?",
"options": ["1/3","1/4","1/5","1/6"],
"correct_answer": "1/6",
"difficulty": 0.3,
"topic": "Probability",
"tags": ["dice"]
},

{
"question": "How many outcomes when tossing two coins?",
"options": ["2","3","4","5"],
"correct_answer": "4",
"difficulty": 0.4,
"topic": "Probability",
"tags": ["coins"]
},

{
"question": "Mean of numbers 2,4,6,8?",
"options": ["4","5","6","7"],
"correct_answer": "5",
"difficulty": 0.4,
"topic": "Statistics",
"tags": ["mean"]
}

]

questions_collection.insert_many(questions)

print("20 Questions inserted successfully!")