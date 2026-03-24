def get_successful_students(students_list,passing_score=60):
    successful_students = {}
    for student in students_list:
        student_scores = student['scores'].values()
        if all(scores >= passing_score for scores in student_scores):
            avg_grade = round(sum(student_scores)/len(student_scores), 2)
            successful_students[student['name']] = avg_grade
    return successful_students
students_math_results = [
{"name": "Олександр"
,
"scores": {"Calculus": 85,
"Algebra": 90,
"Discrete Math": 78}},
{"name": "Марія"
,
"scores": {"Calculus": 65,
"Algebra":
55,
"Discrete Math": 70}},
{"name": "Іван"
,
"scores": {"Calculus": 92,
"Algebra": 88,
"Discrete Math": 95}},
{"name": "Анна"
,
"scores": {"Calculus": 45,
"Algebra": 60,
"Discrete Math": 50}}
]
print(get_successful_students(students_math_results))