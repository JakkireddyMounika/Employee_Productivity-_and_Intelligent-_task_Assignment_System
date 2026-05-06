import pandas as pd
import random

names = ["Arjun","Meena","Ravi","Sneha","Kiran","Divya","Ajay","Priya","Manoj","Latha"]
departments = ["IT","HR","Finance","Sales","Marketing"]
roles = {
    "IT":["Developer","Tester","Data Analyst"],
    "HR":["Manager","Recruiter"],
    "Finance":["Analyst","Accountant"],
    "Sales":["Executive"],
    "Marketing":["Specialist"]
}
skills_pool = ["Python","Java","SQL","Excel","Communication","Leadership","ML","Data Analysis"]

data = []

for i in range(1,101):
    dept = random.choice(departments)
    role = random.choice(roles[dept])
    
    tasks_assigned = random.randint(20,50)
    tasks_completed = random.randint(15,tasks_assigned)
    hours = random.randint(120,180)
    
    avg_time = round(random.uniform(1,5),2)
    
    # Calculations
    efficiency = round(tasks_completed / hours, 2)
    productivity = round((tasks_completed / tasks_assigned)*100, 2)
    
    # 🔹 NEW METRICS
    workload = round(tasks_assigned * avg_time, 2)
    availability_ratio = round(workload / hours, 2)
    
    # Employee Status Logic
    if availability_ratio < 0.7:
        status = "Available"
    elif availability_ratio <= 1:
        status = "Busy"
    else:
        status = "Overloaded"

    data.append([
        f"E{i:03}",
        random.choice(names),
        dept,
        role,
        random.randint(1,8),
        ", ".join(random.sample(skills_pool,3)),
        tasks_assigned,
        tasks_completed,
        avg_time,
        hours,
        random.randint(85,100),
        efficiency,
        productivity,
        workload,
        availability_ratio,
        status
    ])

df = pd.DataFrame(data, columns=[
    "Employee_ID","Name","Department","Role","Experience_Years",
    "Skills","Tasks_Assigned","Tasks_Completed","Avg_Task_Time_Hours",
    "Hours_Worked","Attendance_%","Efficiency","Productivity_Score",
    "Workload","Availability_Ratio","Employee_Status"
])

df.to_csv("employee_productivity_100.csv", index=False)

print("Dataset created successfully with Employee Status 🚀")