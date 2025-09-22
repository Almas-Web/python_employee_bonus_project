salary=float(input("Enter your salary: "))
performance_rating=input("Enter your performance rating (excellent/good/average): ")
bonus=(salary,performance_rating)
if (performance_rating=="excellent"):
    bonus=0.30*salary
elif (performance_rating=="good"):
    bonus=0.20*salary
elif (performance_rating=="average"):
    bonus=0.10*salary
else:
    bonus=0
total_salary=salary+bonus
print(f"Your total salary including bonus is: ${total_salary}")