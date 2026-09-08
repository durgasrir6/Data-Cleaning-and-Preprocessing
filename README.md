# Data Cleaning and Preprocessing – Titanic Dataset

## 📌 Project Overview

This project was completed as part of the **Veda Technology Data Cleaning and Preprocessing Task**.

The objective of this project is to identify and resolve common data quality issues using **Python and Pandas**. The Titanic dataset was selected for performing data inspection, cleaning, preprocessing, and validation.

## 🎯 Objectives

* Load and inspect the Titanic dataset.
* Identify missing and duplicate values.
* Handle missing values appropriately.
* Check and improve data consistency.
* Remove unnecessary spaces from text values.
* Verify and correct data types.
* Check date-format requirements.
* Generate a cleaned dataset.
* Maintain a change log documenting the cleaning process.

## 🛠️ Technologies Used

* Python
* Pandas
* CSV
* GitHub

## 📂 Project Files

| File                  | Description                                 |
| --------------------- | ------------------------------------------- |
| `titanic.csv`         | Original Titanic dataset                    |
| `data_cleaning.py`    | Python program used for data cleaning       |
| `cleaned_titanic.csv` | Final cleaned dataset                       |
| `change_log.txt`      | Record of changes made during preprocessing |

## 🔍 Data Quality Problems Identified

The following data quality issues were checked:

1. Missing values
2. Duplicate rows
3. Extra spaces in text values
4. Inconsistent text formatting
5. Incorrect or inconsistent data types
6. Date-format requirements

## 🧹 Data Cleaning Process

### 1. Missing Values

* **Age:** Missing values were replaced using the median value.
* **Cabin:** Missing values were replaced with `Unknown`.
* **Embarked:** Missing values were replaced using the mode.

### 2. Duplicate Rows

The dataset was checked for duplicate records. Duplicate rows, if present, were removed.

### 3. Extra Spaces

Leading and trailing spaces in text columns were checked and removed.

### 4. Text Consistency

Text values were standardized:

* `Sex` values were converted to lowercase.
* `Embarked` values were converted to uppercase.

### 5. Data Types

Important numerical columns were converted and verified using Pandas numeric data types.

### 6. Date Format

The Titanic dataset does not contain a date column, so no date-format conversion was required.

## 📊 Validation

After cleaning, the dataset was checked again for:

* Missing values
* Duplicate rows
* Dataset shape
* Data types

The cleaned dataset was successfully exported as:

`cleaned_titanic.csv`

## 📋 Change Log

A separate `change_log.txt` file is included in this repository. It documents the preprocessing and cleaning operations performed on the dataset.

## ✅ Result

The Titanic dataset was successfully cleaned and preprocessed using Python and Pandas. The final cleaned dataset is ready for further analysis and visualization.

## 👩‍💻 Project Track

**Data Analytics / Data Cleaning and Preprocessing**

## 🏢 Internship

**Veda Technology – Online Internship**
