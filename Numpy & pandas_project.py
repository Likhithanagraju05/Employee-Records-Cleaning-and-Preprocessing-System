import pandas as pd
import numpy as np

df = pd.read_csv(r'D:\Project Numpy & Pandas\employee_records for project.csv')

print("Columns in CSV:", df.columns)
print(df.head())
print('Missing values in each column:')
print(df.isnull().sum())

# Fill missing Salary with mean salary
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

# Fill missing Age with mean age
df['Age'] = df['Age'].fillna(df['Age'].mean())

# Fill missing string columns with mode
for col in ['Country', 'Department', 'Position']:
    if col in df.columns and df[col].isnull().any():
        mode_val = df[col].mode()
        if not mode_val.empty:
            df[col] = df[col].fillna(mode_val[0])

# Replace inf values with NaN
df.replace([np.inf, -np.inf], np.nan, inplace=True)

# Fill any remaining numeric NaN with column means
df.fillna(df.mean(numeric_only=True), inplace=True)

# --- Remove duplicates ---
print("Original shape:", df.shape)
df.drop_duplicates(inplace=True)
print("After removing duplicates:", df.shape)

# Replace negative salaries with mean salary
mean_salary = df['Salary'].mean()
df['Salary'] = np.where(df['Salary'] < 0, mean_salary, df['Salary'])

# Outlier detection for salary (3 std dev)
salary_mean = df['Salary'].mean()
salary_std = df['Salary'].std()
lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)

# Remove rows where salary is too high or too low
df = df[(df['Salary'] >= lower_bound) & (df['Salary'] <= upper_bound)]

# Save cleaned file
df.to_csv(r'D:\Project Numpy & Pandas\cleaned_indian_employee_data.csv', index=False)

print('Data cleaning completed! Saved as "cleaned_indian_employee_data.csv"')
