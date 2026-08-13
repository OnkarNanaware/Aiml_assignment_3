import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# Load the dataset
df = pd.read_csv('heart.csv')  # Make sure the file is in your working directory

# a) Find Shape of Data
print("a) Shape of Data:")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print("-" * 50)

# b) Find Missing Values
print("\nb) Missing Values:")
print(df.isnull().sum())
print("-" * 50)

# c) Find data type of each column
print("\nc) Data Types:")
print(df.dtypes)
print("-" * 50)

# d) Finding out Zero's
print("\nd) Count of Zeros in each column:")
print((df == 0).sum())
print("-" * 50)

# e) Find Mean age of patients
print("\ne) Mean Age of Patients:")
print(f"Mean Age: {df['Age'].mean():.2f} years")
print("-" * 50)

# f) Extract specific columns and split data
# Extract only Age, Sex, ChestPain, RestBP, Chol
selected_columns = ['Age', 'Sex', 'ChestPain', 'RestBP', 'Chol']
df_selected = df[selected_columns]

print("\nf) Selected Columns (first 5 rows):")
print(df_selected.head())

# Randomly divide dataset in training (75%) and testing (25%)
X = df_selected  # Features
y = df['AHD']    # Assuming 'AHD' is the target column (presence of heart disease)

# Split the data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.25, 
    random_state=42  # For reproducibility
)

print("\n" + "="*50)
print("TRAIN/TEST SPLIT RESULTS:")
print(f"Training set size: {X_train.shape[0]} samples ({X_train.shape[0]/len(df)*100:.1f}%)")
print(f"Testing set size: {X_test.shape[0]} samples ({X_test.shape[0]/len(df)*100:.1f}%)")
print(f"Total samples: {len(df)}")

print("\nTraining set columns:", X_train.columns.tolist())
print("Training set shape:", X_train.shape)
print("Testing set shape:", X_test.shape)

# Optional: Save the splits
X_train.to_csv('X_train.csv', index=False)
X_test.to_csv('X_test.csv', index=False)
y_train.to_csv('y_train.csv', index=False)
y_test.to_csv('y_test.csv', index=False)
print("\nSplit datasets saved as CSV files.")