import pandas as pd

df = pd.read_csv("US_Accidents_March23.csv", nrows=5000)

print("Rows and Columns:", df.shape)
print(df.head())
print(df.columns)
import matplotlib.pyplot as plt

df['Start_Time'] = pd.to_datetime(df['Start_Time'])
df['Hour'] = df['Start_Time'].dt.hour

hourly_accidents = df['Hour'].value_counts().sort_index()

plt.figure(figsize=(10,5))
hourly_accidents.plot(kind='bar')
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.show()
severity_count = df['Severity'].value_counts()

plt.figure(figsize=(6,4))
severity_count.plot(kind='bar')
plt.title('Accidents by Severity')
plt.xlabel('Severity')
plt.ylabel('Count')
plt.show()
weather_count = df['Weather_Condition'].value_counts().head(10)

plt.figure(figsize=(10,5))
weather_count.plot(kind='bar')
plt.title('Top 10 Weather Conditions')
plt.xlabel('Weather Condition')
plt.ylabel('Accident Count')
plt.xticks(rotation=45)
plt.show()