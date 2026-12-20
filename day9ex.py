student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

def grade(value):
    if value>=91:
        return 'Outstanding'
    elif value>=81:
        return 'Exceeds Expectations'
    elif value>=71:
        return 'Acceptable'
    else:
        return 'Fail'

student_grades={}

for student in student_scores:
    student_grades[student]=grade(student_scores[student])

print(student_grades)
