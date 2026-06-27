print("welcome to the Bill Spitter App!")
print()


bill_amount=float(input("Enter total bill amount:"))
number_of_people=int(input("Enter number of people:"))
tip_percentage=int(input("Enter tip percentage(0/5/10/15/20):"))
print("")


if number_of_people<=0:
    print("ask again")



Tip_amount=tip_percentage * bill_amount/100
print(f"Tip amount:{tip_amount}")
print("")

Final_bill = bill_amount+Tip_amount
print(f"per perso:{Per_person}")
print("")
Per_person=Final_bill/number_of_people
print(f"per_person:{per_person}")
print("")
again=input("do you want to split another bill?(yes/no):")
if again.lower()!="yes":
 break
print("thank you for using bill spliter")
continue 




















