import pandas as pd
import numpy as np

# 1. Create Dataset
data = {
    'Name': ['Ram', 'Ravi', 'Sita', 'John', 'Ravi'],
    'Age': [20, 21, np.nan, 23, 21],
    'Marks': [80, 90, 85, 70, 90]
}

df = pd.DataFrame(data)

# 2. Inspect Dataset
print("Original Dataset:")
print(df)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())

# 3. Handle Missing Values
df['Age'] = df['Age'].fillna(df['Age'].mean())

# 4. Remove Duplicate Records
df.drop_duplicates(inplace=True)

# 5. Correct Data Types
df['Age'] = df['Age'].astype(int)
df['Marks'] = df['Marks'].astype(int)

print("\nData Types:")
print(df.dtypes)

# 6. Data Filtering
print("\nStudents with Marks Greater Than 80:")
print(df[df['Marks'] > 80])

# 7. Data Sorting
print("\nSorted Dataset:")
print(df.sort_values(by='Marks'))

# 8. Data Grouping
print("\nGrouping Based on Age:")
print(df.groupby('Age')['Marks'].mean())

# 9. Statistical Analysis
print("\nMean:")
print(df['Marks'].mean())

print("\nMedian:")
print(df['Marks'].median())

print("\nStandard Deviation:")
print(df['Marks'].std())

# 10. Save Cleaned Dataset
df.to_csv("cleaned_data.csv", index=False)

print("\nData Preprocessing Completed Successfully!")