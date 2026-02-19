#WAP to ask the user to enter name of their 3 favarite movies & store them in a list
movies=[]
movie1=(input("Enter first movie:"))
movies.append(movie1)
movie2=(input("Enter second movie:"))
movies.append(movie2)
movie3=(input("Enter third movie:"))
movies.append(movie3)
print(movies)
print(type(movies))

#WAP to check if a list contains a palindrome of elements.
list1=[1,2,3,2,1]
list2=[1,2,3]
copy_list1=list1.copy()
copy_list1.reverse()

if (copy_list1==list1):
    print("Palindrome")
else:
    print("Not Palindrome")
copy_list2=list2.copy()
copy_list2.reverse()
if(copy_list2==list2):
    print("Palindrome")
else:
    print("Not Palindrome")

#WAP to count the number of students with the "A" grade in the given touple ,["C","D","A","A","B","B","A"]
grades=["C","D","A","A","B","B","A"]
print(grades.count("A"))
#store the above values in a list & sort them from "A" to "D"
grade2=["C","D","A","A","B","B","A"] 
grade2.sort()
print(grade2)







