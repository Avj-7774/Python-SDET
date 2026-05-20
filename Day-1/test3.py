name = input("enter student name : ")
marks = int(input("enter marks :"))

#output

print("student name :" , name)
print("student marks :" , marks)

#Write into file

file =open("student.txt", "w")
file.write("name : " + name)
file.write("\n")
file.write("marks :" + str(marks))
file.close()

#Read from file
file = open("student.txt", "r")
data = file.read()

print("\ file data :")
print(data)
file.close()

