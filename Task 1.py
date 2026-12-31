# Use the employees.csv from Day 3
# • Draw a bar chart of average salary per department with title, axis labels and values on the bars
# • Draw a histogram of salaries with 5 bins
# • Draw a scatter plot of id vs salary coloured by department with a legend
# • Draw a line chart of this monthly sales list with markers: 12, 15, 14, 18, 22, 25 (Jan to Jun) and
# save every chart as a PNG

import matplotlib.pyplot as plt
import pandas as pd
# Bar
employees = pd.read_csv("../30-12-2026/employees.csv")

avg_salary = employees.groupby("department")["salary"].mean()

dep = avg_salary.keys()
salary = avg_salary.values
bars = plt.bar(dep,salary)
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.title("Department Salary")
plt.bar_label(bars, fmt="%.2f", padding=3)
plt.show()

# Histogram
plt.hist(salary, bins=5)
plt.title("Salary")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()

# scatter
ids = employees['id'].tolist()
salary = employees['salary'].tolist()
plt.scatter(ids, salary,label='Department')
plt.title("department")
plt.xlabel("Id")
plt.ylabel("Salary")
plt.legend()
plt.show()

#plot 
markers = 12, 15, 14, 18, 22, 25 
month = ["Jan", "Feb","Mar","Apr","May" , "Jun"]
plt.plot(markers,month,label='Sales')
plt.title("monthly sales")
plt.xlabel('Markers')
plt.ylabel('month')
plt.legend()
plt.show()

