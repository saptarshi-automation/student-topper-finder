students = []
marks = []
std = ""
mrk = 0
while std != "end" :
    std = input("Enter name of student: ")
    if std != "end":
        students.append(std)
        mrk = int(input("Enter marks of "+ str(std) + ": "))
        marks.append(mrk)
    
num=0
highscore = 0
for student in students:


    if highscore < marks[num]:
        highscore = marks[num]
        sc = num 

    num=num+1

print(str(students[sc]) + " is the topper with the score of " + str(highscore))


