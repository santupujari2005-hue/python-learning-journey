#TUPLES IN PYTHON:
#Tuples are immutable
Num=(12,23,34,45,56,67,78,89,90)
print(type(Num))
print(Num[0])
print(Num[1])
print(Num[4])

#(tuples object does not support item assignment ,(tup[0]=5)thise is not allow in tuples))
tup=()
print(tup)
print(type(tup))
tup1=(1,)
print(tup1)
print(type(tup1))

tup2=(1,2,3,4,5,6)
print(type(tup2))
print(tup2)
print(tup2[1:3])
print(tup2[-5:-2])

#TUPLE METHODS
Tup=(7,8,9,0,5,18,18,18)
print(Tup.index(8)) #returns index of first occurrence
print(Tup.count(18)) #counts total occurrences