'''names = []

for i in range(3):
    name = input("Enter Name: ")
    names.append(name)

for name in sorted(names) :
    print(name)'''
name = input("Enter Name: ") #--- we can use file = open or with key word , with the "with" keyword there is no neeed to close the file seperately
file = open("names.txt", "a")
file.write(f"{name}\n")
file.close()
with open("names.txt", "r") as file :
    lines = file.readlines()

print(lines)
l = sorted(lines)
for line in l:
    print("hello," , line.rstrip())
 