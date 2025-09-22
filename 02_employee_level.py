employee_1 ={
    "name": "Almas",
    "base_salary": 100000,
    "performance_rating" : "excellent",
    "experience_years": 5
}

employee_experience = employee_1.get("experience_years")
if employee_experience >= 5:
    employee_1["level"] = "Senior"
elif 3 <= employee_experience < 5:
    employee_1["level"] = "Mid"
else:
    employee_1["level"] = "Junior"
performance_rating = employee_1.get("performance_rating")
if performance_rating == "excellent":
    employee_1["bonus_percentage"] = 12000
elif performance_rating == "good":
    employee_1["bonus_percentage"] = 5000
else:
    employee_1["bonus_percentage"] = 2000
print(employee_1)