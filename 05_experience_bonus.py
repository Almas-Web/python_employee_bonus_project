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
years_of_experience=int(input("Enter your years of experience: "))
if years_of_experience > 5:
    bonus += 0.05 * salary
elif 3 <= years_of_experience <= 5:
    bonus += 0.03 * salary
else:
    bonus += 0.01 * salary
total_salary=salary+bonus
print(f"Your total salary including bonus is: ${total_salary}")