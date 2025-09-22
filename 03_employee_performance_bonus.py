# employee bonus calculation 
score =int(input("Enter your performance score (1-100): "))
if score >= 90:
    bonus = 10000
elif 75 <= score < 90:
    bonus = 5000
elif 50 <= score < 75:
    bonus = 2000
else:
    bonus = 0
print(f"Your performance bonus is: ${bonus}")