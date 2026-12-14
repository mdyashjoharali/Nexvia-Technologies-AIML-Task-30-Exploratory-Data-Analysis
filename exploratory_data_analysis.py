import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Student Dataset
data = {
    'Student_ID':[101,102,103,104,105,106,107,108,109,110],
    'Study_Hours':[2,3,4,5,6,7,8,4,5,9],
    'Marks':[45,55,60,65,75,80,90,62,70,95],
    'Attendance':[70,75,80,85,90,92,95,82,88,98]
}

df = pd.DataFrame(data)

print("Dataset")
print(df)

print("\nDataset Info")
print(df.info())

print("\nDescriptive Statistics")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Records")
print(df.duplicated().sum())

# Visualization 1 - Histogram
plt.figure(figsize=(6,4))
plt.hist(df['Marks'], color='skyblue', edgecolor='black')
plt.title('Distribution of Marks')
plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.show()

# Visualization 2 - Box Plot
plt.figure(figsize=(6,4))
plt.boxplot(df['Marks'])
plt.title('Box Plot of Marks')
plt.show()

# Visualization 3 - Scatter Plot
plt.figure(figsize=(6,4))
plt.scatter(df['Study_Hours'], df['Marks'], color='red')
plt.title('Study Hours vs Marks')
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.show()

# Visualization 4 - Bar Chart
plt.figure(figsize=(6,4))
plt.bar(df['Student_ID'], df['Attendance'])
plt.title('Attendance Analysis')
plt.xlabel('Student ID')
plt.ylabel('Attendance')
plt.show()

print("\nEDA Completed Successfully")
