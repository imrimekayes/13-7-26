# start
num_students = int(input('number of students?'))
i = 1
min_grade = 100
while i <= num_students :
    grade = int(input('grade'))
    if grade > 100 or grade < 0 :
         print('number must be between 0 and 100')
    else:
        i += 1
        if grade < min_grade :
            min_grade = grade
        else:
            min_grade = min_grade
print(min_grade)
# stop