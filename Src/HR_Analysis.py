import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(
    "data/WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

# Basic information
print("Dataset Shape:", df.shape)

# Attrition summary
attrition_count = df["Attrition"].value_counts()

print("\nAttrition Count:")
print(attrition_count)

# Attrition rate
employees_left = (df["Attrition"] == "Yes").sum()
total_employees = len(df)

attrition_rate = (employees_left / total_employees) * 100

print("\nTotal Employees:", total_employees)
print("Employees Left:", employees_left)
print("Attrition Rate:", round(attrition_rate, 2), "%")

# Department-wise attrition
department_attrition = df[
    df["Attrition"] == "Yes"
].groupby("Department").size()

print("\nDepartment-wise Attrition:")
print(department_attrition)

# Visualization
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Attrition")

plt.title("Employee Attrition Analysis")
plt.xlabel("Attrition")
plt.ylabel("Employee Count")

plt.savefig(
    "images/Employee_Attrition_Count.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()