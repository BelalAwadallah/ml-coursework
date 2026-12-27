
# import pandas as pd
# import numpy as np


# # ==========================================
# # 1. Data Loading & Inspection
# # ==========================================


# df = pd.read_csv(
#     r"d:\userss\Video\rote\AI\Python\Assignment\4\company_data.csv"
# )


# print("First 10 Rows:")
# print(df.head(10))


# print("\nDataset Information:")
# df.info()


# print("\nMissing Values:")
# print(df.isna().sum())


# # ==========================================
# # 2. Handling Missing Values
# # ==========================================


# salary_median = df['Salary'].median()
# df['Salary'] = df['Salary'].fillna(salary_median)


# df['Bonus'] = df['Bonus'].fillna(0)


# # ==========================================
# # 3. Data Cleaning
# # ==========================================


# df[['First_Name', 'Last_Name']] = df['Employee_Name'].str.split(expand=True)


# df.drop(columns=['Employee_Name'], inplace=True)


# # ==========================================
# # 4. Filtering - Senior IT Employees
# # ==========================================


# Senior_IT = df[
#     (df['Department'] == 'IT') & (df['Years_Experience'] > 8)
# ].copy()

# print("\nSenior IT Employees:")
# print(Senior_IT)


# # ==========================================
# # 5. Performance Mapping
# # ==========================================

# conditions = [
#     df['Evaluation_Score'] > 80,
#     df['Evaluation_Score'].between(50, 80),
#     df['Evaluation_Score'] < 50
# ]

# choices = ['High', 'Medium', 'Low']

# df['Performance_Level'] = np.select(conditions, choices, default='Unknown')

# print("\nPerformance Levels:")
# print(df[['Evaluation_Score', 'Performance_Level']].head(10))


# # ==========================================
# # 6. GroupBy & Aggregation
# # ==========================================

# department_analysis = df.groupby('Department').agg(
#     Total_Salary_Expense=('Salary', 'sum'),
#     Average_Evaluation_Score=('Evaluation_Score', 'mean')
# )

# print("\nDepartment Analysis:")
# print(department_analysis)


# # ==========================================
# # 7. Top 5 Highest-Paid Employees
# # ==========================================

# top_5_employees = df.sort_values('Salary',ascending=False).head(5)[['First_Name', 'Last_Name', 'Salary']]

# print("\nTop 5 Highest-Paid Employees:")
# print(top_5_employees)


# # ==========================================
# # 8. Updating Data - Sales Department
# # ==========================================


# sales_condition = df['Department'] == 'Sales'

# df.loc[sales_condition, 'Salary'] *= 1.10

# print("\nUpdated Sales Salaries:")
# print(df.loc[sales_condition, ['First_Name', 'Last_Name', 'Salary']])


# # ==========================================
# # 9. Exporting Results
# # ==========================================


# df.to_csv('final_employee_report.csv', index=False)

# print("\nAssignment Completed Successfully!")
# print("Final report saved as: final_employee_report.csv")
