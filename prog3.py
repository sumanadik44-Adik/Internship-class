#Q//'''Write a python to input the number of electricity unit consumed and calculate the bill using below rate chat.
#First 100 units:rs.2 per unit
#Next 100 units:rs.3 per unit
#Remaining units:rs.5per unit'''


units=int(input("enter the number of units consumed:"))
bill=0
if units<=100:
    bill=units*2
elif units<=200:
    bill=100*2+(units-100)*3
else:
    bill=100*2+100*3+(units-200)*5
    print(f"the total bill is:rs.{bill}")
            