#List in python
#list of marks can be write in below code
# marks1=60.4
# marks2=78.9
# marks3=89.1
# marks4=67.9
# marks5=45.4

marks=[60.4,78.9,89.1,67.9,45.4]
print(marks)
print(type(marks))
print(len(marks))
print(marks[0])
print(marks[4])
 #you can store multiple values in list
student=("Santosh",89.8,90.9,"Karnataka")
print(student)
print(type(student))
print(len(student))
print(student[0])
print(student[3]) #student[4] give error:tuple index out of range

#list are mutable and string are immutable
str="hello"
print(str[0])
#str[0]="y" if you run thise line gives the error ,'str' object does not support item assignment

#list are mutable
Student=["karan",78,89,"ram"]
print(Student[2])
Student[0]="Santosh"
print(Student)

#LIST SLICING
marks1=(90,89,98,96,29,00)
print(marks1[0:2])
print(marks1[:])
print(marks1[-4:])
print(marks1[-5:-4])

#LIST METHODS
number=[2,1,3]
number.append(4)
print(number)
number.sort()
print(number)
number.sort(reverse=True)
print(number)
number.reverse()
print(number)

#you can also reverse the strings
name=["santosh","Karan","rahul","virat"]
name.append("Apple")
print(name)
print(name.sort())
name.sort()
print(name)
name.sort(reverse=True)
print(name)
name.reverse()
print(name)
name.insert(0,"Rihith") #insert(indx,name)
print(name)
name.remove("Karan")
print(name)
name.pop(3)
print(name)


