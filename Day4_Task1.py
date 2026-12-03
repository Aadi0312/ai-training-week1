import os
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# 1. Load employees.csv (or create sample data if file doesn't exist)
if os.path.exists("Employees.csv"):
    df = pd.read_csv("Employees.csv")
else:
    df = pd.DataFrame({
        "id": range(101, 116),
        "name": [f"Emp_{i}" for i in range(1, 16)],
        "department": ["Engineering","Sales","HR", "Engineering", "Marketing", "Sales","Engineering",
         "HR", "Marketing", "Sales", "Engineering", "Sales", "HR",  "Marketing","Engineering", ],
        "salary": [
            85000, 62000,55000, 92000, 60000, 68000, 88000, 58000, 63000,
            71000,95000, 64000,59000,61000, 90000,],
    })
    #1:Chart 1: Bar Chart of Average Salary per Department ---:
plt.figure(figsize=(8,5))
avg_salary=df.groupby("department")["salary"].mean()
bars=plt.bar(avg_salary.index,avg_salary.to_numpy(dtype=float),
            color= ["#4C72B0", "#55A868", "#C44E52", "#8172B2"],)
plt.title("Average Salary per Department",fontsize=14,fontweight="bold")
plt.xlabel("Department",fontsize=12)
plt.ylabel("Average_Salary",fontsize=12)
# Add values on top of the bars:
for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2,
        yval + 1000,
        f"${yval:,.0f}",
        ha="center",
        va="bottom",
        fontweight="bold",
    )
plt.tight_layout()
plt.savefig("1_avg_salary_bar.png", dpi=300)
plt.show()
plt.close()
# --- Chart 2: Histogram of Salaries with 5 Bins ---
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, color="#55A868", edgecolor="black", alpha=0.8)
plt.title("Salary Distribution (5 Bins)", fontsize=14, fontweight="bold")
plt.xlabel("Salary", fontsize=12)
plt.ylabel("Number of Employees", fontsize=12)
plt.tight_layout()
plt.savefig("2_salary_histogram.png", dpi=300)
plt.show()
plt.close()
# --- Chart 3: Scatter Plot of ID vs Salary Coloured by Department ---
plt.figure(figsize=(8, 5))
departments = df["department"].unique()
colors = plt.cm.Set1(np.linspace(0, 1, len(departments)))
for dept, color in zip(departments, colors):
    subset = df[df["department"] == dept]
    plt.scatter(subset["id"], subset["salary"], label=dept, color=color, s=80, alpha=0.85)   
plt.title("Employee ID vs. Salary by Department", fontsize=14, fontweight="bold")
plt.xlabel("Employee ID", fontsize=12)
plt.ylabel("Salary", fontsize=12)
plt.legend(title="Department")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("3_id_vs_salary_scatter.png", dpi=300)
plt.show()
plt.close()
# --- Chart 4: Line Chart of Monthly Sales ---:
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
plt.figure(figsize=(8, 5))
plt.plot(months,sales,marker="o",linestyle="-", color="#C44E52",linewidth=2,
    markersize=8,)
plt.title("Monthly Sales (Jan - Jun)", fontsize=14, fontweight="bold")
plt.xlabel("Month", fontsize=12)
plt.ylabel("Sales (in thousands)", fontsize=12)
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("4_monthly_sales_line.png", dpi=300)
plt.show()
plt.close()
fig, axs = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle(
    "Employee & Sales Data Dashboard", fontsize=16, fontweight="bold"
)
avg_salary=df.groupby("department")["salary"].mean()

# Subplot 1: Bar
bars = axs[0, 0].bar(
    avg_salary.index,
    avg_salary.values,
    color=["#4C72B0", "#55A868", "#C44E52", "#8172B2"],
)
axs[0, 0].set_title("Average Salary per Department")
axs[0, 0].set_ylabel("Salary ($)")
for bar in bars:
    yval = bar.get_height()
    axs[0, 0].text(
        bar.get_x() + bar.get_width() / 2,
        yval + 1000,
        f"${yval:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9,
    )

# Subplot 2: Histogram
axs[0, 1].hist(df["salary"], bins=5, color="#55A868", edgecolor="black")
axs[0, 1].set_title("Salary Distribution")
axs[0, 1].set_xlabel("Salary ($)")
axs[0, 1].set_ylabel("Frequency")

# Subplot 3: Scatter
departments = df["department"].unique()
colors = plt.cm.Set1(np.linspace(0, 1, len(departments)))
for dept, color in zip(departments, colors):
    subset = df[df["department"] == dept]
    axs[1, 0].scatter(subset["id"], subset["salary"], label=dept, color=color)
axs[1, 0].set_title("Employee ID vs. Salary")
axs[1, 0].set_xlabel("Employee ID")
axs[1, 0].set_ylabel("Salary ($)")
axs[1, 0].legend(title="Department", fontsize=8)

# Subplot 4: Line
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
axs[1, 1].plot(months, sales, marker="o", color="#C44E52", linewidth=2)
axs[1, 1].set_title("Monthly Sales (Jan - Jun)")
axs[1, 1].set_xlabel("Month")
axs[1, 1].set_ylabel("Sales")

plt.tight_layout(rect=(0, 0.03, 1, 0.95))
plt.savefig("bonus_combined_dashboard.png", dpi=300)
plt.show()
plt.close()
print("All 5 PNG charts generated successfully!")