import json

def get_successful_students(students_list,passing_score=60):
    successful_students = {}
    for student in students_list:
        student_scores = student['scores'].values()
        if all(scores >= passing_score for scores in student_scores):
            avg_grade = round(sum(student_scores)/len(student_scores), 2)
            successful_students[student['name']] = avg_grade
    return successful_students
with open("student_math.json", "r", encoding='utf-8') as file:
    students_math_results = json.load(file)
print(get_successful_students(students_math_results))