import pandas as pd

# ==========================================
# VEDA TECHNOLOGY - DATA CLEANING PROJECT
# Dataset: Titanic
# ==========================================

print("=" * 60)
print("VEDA TECHNOLOGY - DATA CLEANING AND PREPROCESSING")
print("=" * 60)

# ------------------------------------------
# 1. LOAD DATASET
# ------------------------------------------

df = pd.read_csv("titanic.csv")

print("\n1. DATASET LOADED SUCCESSFULLY")
print("-" * 40)

print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))

# ------------------------------------------
# 2. INITIAL DATA INSPECTION
# ------------------------------------------

print("\n2. DATASET INFORMATION")
print("-" * 40)

df.info()

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows Before Cleaning:")
print(df.duplicated().sum())

# ------------------------------------------
# 3. CREATE CHANGE LOG
# ------------------------------------------

changes = []

# ------------------------------------------
# 4. HANDLE MISSING VALUES
# ------------------------------------------

# Age - fill missing values using median
age_missing = df["Age"].isnull().sum()

if age_missing > 0:
    age_median = df["Age"].median()
    df["Age"] = df["Age"].fillna(age_median)

    changes.append(
        f"Age: {age_missing} missing values filled with median ({age_median})"
    )

# Cabin - too many missing values, fill with Unknown
cabin_missing = df["Cabin"].isnull().sum()

if cabin_missing > 0:
    df["Cabin"] = df["Cabin"].fillna("Unknown")

    changes.append(
        f"Cabin: {cabin_missing} missing values replaced with 'Unknown'"
    )

# Embarked - fill missing values using mode
embarked_missing = df["Embarked"].isnull().sum()

if embarked_missing > 0:
    embarked_mode = df["Embarked"].mode()[0]
    df["Embarked"] = df["Embarked"].fillna(embarked_mode)

    changes.append(
        f"Embarked: {embarked_missing} missing values filled with mode ({embarked_mode})"
    )

# ------------------------------------------
# 5. REMOVE DUPLICATE ROWS
# ------------------------------------------

duplicate_count = df.duplicated().sum()

if duplicate_count > 0:
    df = df.drop_duplicates()

    changes.append(
        f"Duplicates: {duplicate_count} duplicate rows removed"
    )
else:
    changes.append("Duplicates: No duplicate rows found")

# ------------------------------------------
# 6. REMOVE EXTRA SPACES FROM TEXT COLUMNS
# ------------------------------------------

text_columns = df.select_dtypes(include=["object"]).columns

spaces_fixed = 0

for column in text_columns:
    before = df[column].copy()

    df[column] = df[column].apply(
        lambda x: x.strip() if isinstance(x, str) else x
    )

    spaces_fixed += (before != df[column]).sum()

if spaces_fixed > 0:
    changes.append(
        f"Extra Spaces: Removed extra leading/trailing spaces from {spaces_fixed} values"
    )
else:
    changes.append("Extra Spaces: No extra spaces found")

# ------------------------------------------
# 7. STANDARDIZE TEXT CASE
# ------------------------------------------

# Sex column
if "Sex" in df.columns:
    df["Sex"] = df["Sex"].str.lower()

# Embarked column
if "Embarked" in df.columns:
    df["Embarked"] = df["Embarked"].str.upper()

changes.append(
    "Text Consistency: Standardized 'Sex' to lowercase and 'Embarked' to uppercase"
)

# ------------------------------------------
# 8. CHECK AND FIX DATA TYPES
# ------------------------------------------

# Convert numerical columns to numeric type
numeric_columns = [
    "PassengerId",
    "Survived",
    "Pclass",
    "Age",
    "SibSp",
    "Parch",
    "Fare"
]

for column in numeric_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

changes.append(
    "Data Types: Verified and converted numerical columns to numeric data types"
)

# ------------------------------------------
# 9. DATE FORMAT CHECK
# ------------------------------------------

# Titanic dataset does not contain a date column
changes.append(
    "Date Format: No date column is available in the Titanic dataset; therefore no date conversion was required"
)

# ------------------------------------------
# 10. FINAL DATA QUALITY CHECK
# ------------------------------------------

print("\n3. DATA CLEANING COMPLETED")
print("-" * 40)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

print("\nFinal Dataset Shape:")
print(df.shape)

# ------------------------------------------
# 11. SAVE CLEANED DATASET
# ------------------------------------------

df.to_csv("cleaned_titanic.csv", index=False)

print("\nCleaned dataset saved as:")
print("cleaned_titanic.csv")

# ------------------------------------------
# 12. SAVE CHANGE LOG
# ------------------------------------------

with open("change_log.txt", "w", encoding="utf-8") as file:

    file.write("VEDA TECHNOLOGY - DATA CLEANING CHANGE LOG\n")
    file.write("=" * 55 + "\n\n")

    for i, change in enumerate(changes, start=1):
        file.write(f"{i}. {change}\n")

print("\nChange log saved as:")
print("change_log.txt")

# ------------------------------------------
# 13. DISPLAY FINAL DATASET
# ------------------------------------------

print("\n4. FIRST 5 ROWS OF CLEANED DATA")
print("-" * 40)

print(df.head())

print("\n" + "=" * 60)
print("DATA CLEANING AND PREPROCESSING COMPLETED SUCCESSFULLY!")
print("=" * 60)