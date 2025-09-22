employee={
    "name": "Almas",
    "base_salary": 100000,
    "performance_rating" : "excellent",
    "experience_years": 5
}
# Determine employee level based on years of experience
employee_experience = employee.get("experience_years")
if employee_experience >= 5:
    employee["level"] = "Senior"
elif 3 <= employee_experience < 5:
    employee["level"] = "Mid"
else:
    employee["level"] = "Junior"
# Calculate performance bonus based on performance rating
performance_rating = employee.get("performance_rating")
if performance_rating == "excellent":
    performance_bonus = 0.30 * employee["base_salary"]
elif performance_rating == "good":
    performance_bonus = 0.20 * employee["base_salary"]
elif performance_rating == "average":
    performance_bonus = 0.10 * employee["base_salary"]
else:
    performance_bonus = 0
# Calculate experience bonus based on years of experience
if employee_experience > 5:
    experience_bonus = 0.05 * employee["base_salary"]
elif 3 <= employee_experience <= 5:
    experience_bonus = 0.03 * employee["base_salary"]
else:
    experience_bonus = 0.01 * employee["base_salary"]
# Total bonus is the sum of performance and experience bonuses
total_bonus = performance_bonus + experience_bonus
total_salary = employee["base_salary"] + total_bonus
print(f"Employee Details: {employee}")
print(f"Total Bonus: ${total_bonus}")
print(f"Total Salary including Bonus: ${total_salary}")