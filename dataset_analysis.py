import pandas as pd

# Load Dataset
df = pd.read_csv("ats_resume_dataset_elite_v3.csv")

print("=" * 50)
print("ATS Resume Dataset Analysis")
print("=" * 50)

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Column Names
print("\nColumns:")
print(df.columns.tolist())

# First 5 Rows
print("\nFirst 5 Rows:")
print(df.head())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Data Types
print("\nData Types:")
print(df.dtypes)

# Shortlisted Distribution
print("\nShortlisted Candidates:")
print(df["shortlisted"].value_counts())

# Job Roles Distribution
print("\nTop Job Roles:")
print(df["job_role"].value_counts().head(10))

print("\nDataset Analysis Completed Successfully!")