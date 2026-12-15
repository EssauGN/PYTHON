marks = [65, 80, 45, 90, 70]

#Ku print list nzima
print(marks)

#Ku print mark ya kwanza
print(marks[0])

#kuprint mark ya mwisho
print(marks[-1])

#kuongeza mark 85
marks.append(85)
print(marks)

#Kubadili mark 45 kuwa 50
marks[2] = 50
print(marks)

#kuondoa mark 65
marks.remove(65)
print(marks)

#Kutumia for loop kuprint marks zilizobaki
for mark in marks:
    print(mark)