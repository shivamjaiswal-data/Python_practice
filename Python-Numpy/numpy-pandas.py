import numpy as np
import pandas as pd



a = np.array([45, 67, 89, 34, 56, 78, 90, 23, 66, 55])

b = np.array([20, 30, 40, 50, 60, 70, 80, 90, 100, 110])

print("First array is:")
print(a)

print("Second array is:")
print(b)


# some numpy operations

print("Addition:")
print(a + b)

print("Subtraction:")
print(a - b)

print("Average marks:", np.mean(a))

print("Maximum marks:", np.max(a))

print("Minimum marks:", np.min(a))


# creating dataframe using pandas

data = {
    'Name': ['Rahul', 'Aman', 'Shivam', 'Rohit', 'Karan',
             'Ankit', 'Vikas', 'Sumit', 'Ravi', 'Ajay'],
    'Marks': a,

    'Attendance': b
}

df = pd.DataFrame(data)

print("\nComplete Data:")
print(df)


# checking data

print("\nFirst five records:")
print(df.head())

print("\nLast five records:")
print(df.tail())

print("\nData information:")
print(df.info())

print("\nStatistical information:")
print(df.describe())


# adding one new column

df['Result'] = np.where(df['Marks'] >= 40, 'Pass', 'Fail')

print("\nAfter adding result column:")
print(df)


# filtering data

print("\nStudents having marks above 50:")
print(df[df['Marks'] > 50])


# calculating some values

print("\nAverage marks:")
print(df['Marks'].mean())

print("\nTotal attendance:")
print(df['Attendance'].sum())


# sorting data

df = df.sort_values(by='Marks', ascending=False)

print("\nSorted data:")
print(df)


# updating data

df.loc[0, 'Marks'] = 95

print("\nAfter updating marks:")
print(df)


# saving data into csv

df.to_csv('student_data.csv', index=False)

print("\nFile saved successfully")