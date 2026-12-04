students = {}

with open("bleach.csv") as file:
    for line in file :
        row, cloumnn = line.rstrip().split(",")
        students[row] = cloumnn

studentsL = sorted(students.keys())
for i in studentsL :
    print(i,"'s first name is ", students[i], sep="")