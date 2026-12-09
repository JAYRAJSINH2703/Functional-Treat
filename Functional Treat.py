marks=[21,79,55,99,100,98,50,89,90,100,78,77,67,54,45,96,94,91,81,100]



print("Total Number of Student :",len(marks))
print("Highest Marks :",max(marks))
print("Lowest Marks :",min(marks))
print("Average of Numbers :",sum(marks)/20)



passed=0
failed=0
fullmark=0

for mark in marks:
    if (mark>=40): 
        passed+=1

    else:
        failed+=1

    if (mark==100):
         fullmark+=1



print("Passed Studet :",passed)
print("Failed student :",failed)
print("Student Who got 100 marks :",fullmark)

print("Pass percentage",passed/len(marks)*100)


print("Student in acsending order :",sorted(marks))
print("Student in Reverse order :",sorted(marks,reverse=True))


neev=int(input("Enter Your Marks"))

if neev in marks:
    print("available in list :",neev)

else:
    print("This marks is not in list ")


a=0
b=0
c=0
d=0
e=0
f=0

if (marks>=40):
    a+=1
    



