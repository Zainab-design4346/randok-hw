units=int(input("Enter the number of units consumed: "))
if units<50:
    amount=units*2.60
    tax=50
elif units<=100:
    amount=450+(units-50)*3.25
    tax=100
elif units<=200:
    amount=450+600+(units-100)*5.26
    tax=150
else:
    amount=450+600+1052+(units-200)*7.75
    tax=200

total=amount+tax
print("Electricity bill =",total, end="$")

