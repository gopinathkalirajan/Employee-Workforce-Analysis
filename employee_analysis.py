
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel("Employee_Company_Dataset_500.xlsx",
                   sheet_name="Employees")

# Basic information
print("Total Employees:", len(df))
print("Total Salary:", df["Salary_INR"].sum())
print("Average Salary:", df["Salary_INR"].mean())
print("Maximum Salary:", df["Salary_INR"].max())
print("Minimum Salary:", df["Salary_INR"].min())

# Department-wise analysis
department = df.groupby("Department").agg(
    Employee_Count=("Employee_ID", "count"),
    Average_Salary=("Salary_INR", "mean"),
    Total_Salary=("Salary_INR", "sum")
)

print("\nDepartment Analysis:")
print(department)

# Chart
department["Employee_Count"].plot(kind="bar")
plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()
