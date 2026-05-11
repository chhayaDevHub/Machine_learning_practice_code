# Machine_learning_practice_code
This repository contains small Python codes and beginner-friendly examples that explain basic Machine Learning concepts such as data preprocessing, one-hot encoding, regression, classification, NumPy, Pandas, and model training. Each task is designed to help understand ML concepts step-by-step with simple explanations and practical implementation.
Machine Learning Data Preprocessing Steps

This project demonstrates the basic and important preprocessing techniques used before building a Machine Learning model using Python and Scikit-learn.

The preprocessing steps included in this project are:
1.Missing Data Handling
2.Encoding Categorical Data
3.Feature Scaling
4.Train-Test Splitting
1. Missing Data Handling

In real-world datasets, some values may be missing (NaN or None).
Machine Learning models cannot work properly with missing values, so we need to handle them.
Dataset Example
The dataset contains:Name,Age,Salary
Methods:df.isnull().sum(),df.dropna(),df['Age'].fillna(df['Age'].mean(), inplace=True)

2. Encoding Categorical Data
Machine Learning models work with numerical data only.Categorical values like "Male", "Female", or city names must be converted into numbers.
LabelEncoding , One Hot Encoding

3. Feature Scaling:
Different features may have different ranges.
StandardScaler,MinMaxScaler

5. Train-Test Split
Machine Learning models should be trained on one part of the data and tested on another part.


