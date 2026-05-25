import pandas as pd

# Data load karo
df = pd.read_csv('ml_practice_dataset.csv')

print("Original Data Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

# Missing values fill karo
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
df['Experience'] = df['Experience'].fillna(df['Experience'].mean())

print("Missing values after cleaning:")
print(df.isnull().sum())

# Wrong age fix karo (18 se 80 ke beech hona chahiye)
df = df[df['Age'] >= 18]
df = df[df['Age'] <= 80]

print("After Age cleaning:")
print("Total rows:", len(df))
print("Max Age:", df['Age'].max())
print("Min Age:", df['Age'].min())

# Negative experience fix karo
df = df[df['Experience'] >= 0]

print("After Experience cleaning:")
print("Total rows:", len(df))
print("Min Experience:", df['Experience'].min())

# Gender standardize karo
df['Gender'] = df['Gender'].str.strip()
df['Gender'] = df['Gender'].replace({'F': 'Female', 'female': 'Female', 'M': 'Male', 'male': 'Male'})

print("Gender values after cleaning:")
print(df['Gender'].value_counts())

# Clean data CSV mein save karo
df.to_csv('clean_data.csv', index=False)
print("Clean data saved!")
print("Final Shape:", df.shape)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('clean_data.csv')

st.title("🧹 ML Data Cleaning Dashboard")
st.markdown("---")

# Basic Stats
st.header("📊 Basic Statistics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Rows", len(df))
col2.metric("Total Columns", len(df.columns))
col3.metric("Avg Salary", f"Rs. {int(df['Salary'].mean()):,}")

st.markdown("---")

# Gender Distribution
st.header("👥 Gender Distribution")
st.bar_chart(df['Gender'].value_counts())

st.markdown("---")

# Department wise Salary
st.header("🏢 Department wise Avg Salary")
dept_salary = df.groupby('Department')['Salary'].mean().round(2)
st.bar_chart(dept_salary)

st.markdown("---")

# Age Distribution
st.header("📈 Age Distribution")
fig, ax = plt.subplots()
df['Age'].hist(bins=20, ax=ax, color='skyblue')
ax.set_xlabel('Age')
ax.set_ylabel('Count')
st.pyplot(fig)

st.markdown("---")