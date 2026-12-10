import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# Load the public Titanic dataset.
# If data/titanic.csv is not present, download it directly from the public source.
DATA_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
DATA_FILE = "data/titanic.csv"

print("TITANIC DATASET ANALYSIS")
print("=" * 40)

if os.path.exists(DATA_FILE):
    data = pd.read_csv(DATA_FILE)
    print("Loaded dataset from:", DATA_FILE)
else:
    print("Local CSV not found. Loading dataset from the public GitHub source...")
    data = pd.read_csv(DATA_URL)
    data.to_csv(DATA_FILE, index=False)
    print("Dataset downloaded and saved to:", DATA_FILE)

# 1. Explore the dataset
print("\nFIRST 5 RECORDS")
print(data.head())

print("\nDATASET SHAPE (rows, columns)")
print(data.shape)

print("\nDATASET INFORMATION")
data.info()

print("\nSTATISTICAL SUMMARY")
print(data.describe(include="all"))

# 2. Check data quality
print("\nMISSING VALUES BEFORE CLEANING")
print(data.isnull().sum())

print("\nDUPLICATE RECORDS")
print(data.duplicated().sum())

# 3. Clean the data
cleaned_data = data.drop_duplicates().copy()

for column in cleaned_data.select_dtypes(include=np.number).columns:
    cleaned_data[column] = cleaned_data[column].fillna(cleaned_data[column].median())

for column in cleaned_data.select_dtypes(include="object").columns:
    mode_values = cleaned_data[column].mode()
    if not mode_values.empty:
        cleaned_data[column] = cleaned_data[column].fillna(mode_values[0])

print("\nMISSING VALUES AFTER CLEANING")
print(cleaned_data.isnull().sum())

# 4. Filter, sort, group and aggregate
print("\nPASSENGERS WITH FARE ABOVE AVERAGE")
print(cleaned_data[cleaned_data["fare"] > cleaned_data["fare"].mean()]
      [["class", "sex", "age", "fare", "survived"]].head(10))

print("\nTOP 10 HIGHEST FARES")
print(cleaned_data.nlargest(10, "fare")[["class", "sex", "age", "fare"]])

print("\nSURVIVAL COUNT (0 = No, 1 = Yes)")
print(cleaned_data["survived"].value_counts().sort_index())

print("\nSURVIVAL RATE BY PASSENGER CLASS")
print(cleaned_data.groupby("class", observed=False)["survived"].mean().round(3))

print("\nSURVIVAL RATE BY GENDER")
print(cleaned_data.groupby("sex")["survived"].mean().round(3))

print("\nAVERAGE FARE BY PASSENGER CLASS")
print(cleaned_data.groupby("class", observed=False)["fare"].mean().round(2))

# 5. Relationship analysis
print("\nCORRELATION BETWEEN NUMERIC VARIABLES")
print(cleaned_data.select_dtypes(include=np.number).corr().round(2))

# 6. Visualizations
plt.figure(figsize=(8, 5))
sns.countplot(data=cleaned_data, x="class", hue="survived")
plt.title("Survival Count by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.savefig("outputs/survival_by_class.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(data=cleaned_data, x="sex", y="survived", errorbar=None)
plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")
plt.ylim(0, 1)
plt.tight_layout()
plt.savefig("outputs/survival_by_gender.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
sns.histplot(data=cleaned_data, x="age", hue="survived", bins=25, kde=True)
plt.title("Age Distribution by Survival")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.savefig("outputs/age_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
sns.heatmap(cleaned_data.select_dtypes(include=np.number).corr(),
            annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("outputs/correlation_heatmap.png", dpi=300)
plt.close()

# 7. Save cleaned data and a text summary
cleaned_data.to_csv("outputs/cleaned_titanic.csv", index=False)

summary = f"""TITANIC DATA ANALYSIS SUMMARY
================================
Rows in source dataset: {len(data)}
Rows after duplicate removal: {len(cleaned_data)}
Number of columns: {cleaned_data.shape[1]}
Overall survival rate: {cleaned_data['survived'].mean():.2%}

Survival rate by gender:
{cleaned_data.groupby('sex')['survived'].mean().round(3).to_string()}

Survival rate by passenger class:
{cleaned_data.groupby('class', observed=False)['survived'].mean().round(3).to_string()}

Cleaning method:
- Duplicate rows removed.
- Missing numeric values filled using the median.
- Missing text values filled using the mode.
"""
with open("outputs/analysis_summary.txt", "w", encoding="utf-8") as file:
    file.write(summary)

print("\nAnalysis summary saved in outputs/analysis_summary.txt")
print("Charts and cleaned dataset saved in the outputs folder.")
print("\nPROJECT COMPLETED SUCCESSFULLY!")
