x=int(input("Enter the mark of maths"))
y=int(input("Enter the mark of python"))
z=int(input("Enter the mark of chemistry"))
TM=x+y+z
Avg=TM/3
if Avg>=80:
 G="A"
elif Avg<80 and Avg>=60:
 G="B"
else:
 G="C"
print("Total Marks=",TM,"Average Marks=",Avg,"Grade=",G)
