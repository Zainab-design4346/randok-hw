med=input("Did you have medical certificate? (yes/no):")
att=int(input("Enter your attendance (number only):"))

if med=="yes":
    print("You are allowed to sit in exam")
elif med=="no":
   if att>=75:
       print("You are allowed to sit in exam")
   else:
       print("You are not allowed to sit in exam")