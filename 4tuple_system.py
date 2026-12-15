student = ("Essau", "Telecommunication", 2, 85, 85)

#kuprint tuple nzima
print(student)

#Print jina la student
print(student[0])

#Print programu
print(student[1])

#Print level
print(student[2])

#Print marks
print(student[3])
print(student[4])

#print how many times marks 85 appear in the tuple
print(student.count(85))

for item in student:
    print(item)
    
#Change tuple to list
student_list = list(student)
print(student_list)