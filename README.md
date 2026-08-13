# Heart Disease Dataset — Data Preparation

## Objective

Perform basic data preparation and exploratory analysis on the **Heart Disease dataset** and divide the dataset into training and testing sets.

## Dataset

Download the Heart Disease dataset from Kaggle:

**Dataset:** Heart Disease (`heart.csv`)
**Source:** Kaggle — Zhao Ying Zhu

## Tasks

The following operations must be performed on the given dataset:

### a) Find Shape of Data

Determine the number of **rows and columns** present in the dataset.

### b) Find Missing Values

Check each column for missing or null values and report the number of missing values.

### c) Find Data Type of Each Column

Display the data type of every column in the dataset.

### d) Find Zeros

Identify and count the number of **zero values** present in the dataset.

### e) Find Mean Age of Patients

Calculate the **mean age** of all patients in the dataset.

### f) Extract Selected Columns

Create a new dataset containing only the following columns:

* `Age`
* `Sex`
* `ChestPain`
* `RestBP`
* `Chol`

## Train-Test Split

Randomly divide the prepared dataset into:

* **Training dataset:** 75%
* **Testing dataset:** 25%

Use a random split so that the records are distributed randomly between the training and testing sets.

## Expected Outcome

After completing this practical, you should be able to:

* Load a CSV dataset using Pandas.
* Examine the shape and structure of a dataset.
* Identify missing values.
* Check column data types.
* Count zero values.
* Calculate the mean of a numerical column.
* Select specific columns from a DataFrame.
* Split a dataset into training and testing sets.

## Technologies

* Python
* Pandas
* NumPy
* Scikit-learn

## Reference

[Kaggle Heart Disease Dataset](https://www.kaggle.com/zhaoyingzhu/heartcsv)
