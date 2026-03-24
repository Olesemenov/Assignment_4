def get_successful_students(students_list,passing_score=60):
    successful_students = {}
    for student in students_list:
        if all(scores >= passing_score for scores in student['score'].values()):
            successful_students.append(student)
    avg_grade = sum(scores for scores in successful_students)/len(scores for scores in successful_students)
    successful_students[student['Name']] = avg_grade
    return successful_students
print(get_successful_students())