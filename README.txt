# Nigeria Used Laptop Price Estimation Dataset
### A Synthetic Educational Dataset for Data Analysis and Machine Learning

**Project:** Used Laptop Price Estimator  
**Dataset Name:** Nigeria Used Laptop Listings — Synthetic Learning Dataset  
**Dataset Type:** Synthetic (Artificially Generated)  
**Number of Records:** 1,000 (where applicable to the expanded dataset)  
**Currency:** Nigerian Naira (NGN)  
**File Format:** CSV (Comma-Separated Values)  
**Primary Purpose:** Data Analysis, Data Visualisation and Machine Learning Education  
**Target Variable:** `asking_price_ngn`

---

# 1. Introduction

The Nigeria Used Laptop Price Estimation Dataset is a synthetic educational dataset designed to support the study and practical application of data science and introductory machine learning.

The dataset contains artificially generated records representing hypothetical used-laptop specifications and their corresponding simulated asking prices.

It was developed to provide a structured dataset for learning how to manipulate data, identify patterns, perform exploratory data analysis, visualise relationships between variables, and experiment with machine learning regression algorithms.

The dataset focuses on laptop characteristics that may influence the estimated resale value of a used computer.

These characteristics include:

- Laptop brand.
- Laptop model.
- Processor type.
- Processor generation.
- RAM capacity.
- Storage capacity.
- Storage technology.
- Laptop condition.
- Advertised asking price.

The dataset uses Nigerian Naira (NGN) as its currency to provide a Nigerian context for the proposed Used Laptop Price Estimator project.

**Important:** All records and prices in this dataset are synthetic. They do not represent verified listings, actual completed transactions, or independently collected Nigerian market prices.

# 2. Purpose of the Dataset

The primary purpose of this dataset is to provide a practical learning resource for students and beginners interested in data analysis and machine learning.

Its objectives include:

1. Providing structured laptop specification data for practical Python exercises.
2. Demonstrating data loading and manipulation using Pandas.
3. Applying NumPy for numerical operations.
4. Identifying missing values and duplicate records.
5. Practising data cleaning and preprocessing.
6. Performing exploratory data analysis.
7. Creating meaningful visualisations using Matplotlib.
8. Understanding the relationship between laptop specifications and simulated prices.
9. Experimenting with supervised machine learning regression algorithms.
10. Supporting the development of an educational Used Laptop Price Estimator application.

# 3. Project Background

The Used Laptop Price Estimator is an educational machine learning project designed to estimate the possible resale asking price of a used laptop based on its specifications.

The application accepts information about a laptop and uses a trained regression model to produce a numerical price estimate.

The objective is to demonstrate how machine learning can be applied to a practical pricing problem.

The dataset provides the structured input and target variables required for experimentation.

Because the dataset is synthetic, the resulting model demonstrates a learning workflow rather than a validated real-world laptop valuation system.

# 4. Dataset Overview

The dataset consists of structured records containing laptop specifications and corresponding simulated asking prices.

Each row represents a hypothetical used-laptop record, while each column represents a particular characteristic of that laptop.

The dataset is stored in CSV format, making it compatible with Python libraries such as Pandas and NumPy.

| Attribute | Description |
|---|---|
| Dataset name | Nigeria Used Laptop Price Estimation Dataset |
| Dataset type | Synthetic |
| Number of records | 1,000, where applicable |
| Currency | Nigerian Naira |
| File format | CSV |
| Primary application | Used Laptop Price Estimation |
| Machine learning task | Supervised Regression |
| Target variable | asking_price_ngn |
| Intended audience | Students and beginner data scientists |

# 5. Data Generation and Methodology

The dataset was synthetically generated for educational and machine learning experimentation.

Hypothetical laptop records were created using combinations of laptop specifications, including brand, processor, RAM, storage capacity, storage type, and condition.

Simulated asking prices were assigned to these records to create a numerical target variable for regression experiments.

The generated dataset allows students to practise the complete process of preparing data for machine learning without requiring access to a commercial marketplace database.

However, the generated prices should not be interpreted as actual market valuations.

The relationship between specifications and simulated prices depends on the assumptions and rules used during dataset generation.

For this reason, any model trained on the dataset may learn those artificial relationships rather than genuine Nigerian used-laptop market behaviour.

---

# 6. Dataset Structure and Data Dictionary

The dataset contains columns representing laptop specifications, pricing information, and supporting metadata.

[Retain the complete column-by-column data dictionary from the previous documentation, using the actual column names in the CSV.]

# 7. Data Quality Assessment

The dataset can be inspected for:

- Missing values.
- Duplicate records.
- Incorrect data types.
- Inconsistent categorical values.
- Invalid numerical values.
- Unusual price distributions.

These checks are important because even synthetic datasets require proper validation before analysis.

# 8. Exploratory Data Analysis

Exploratory Data Analysis (EDA) involves examining data using statistical operations and visualisations to understand its structure and identify patterns.

Recommended operations include:

- Dataset inspection.
- Descriptive statistics.
- Missing-value analysis.
- Duplicate checking.
- Price distribution analysis.
- Average price by brand.
- RAM versus asking price.
- Storage capacity versus asking price.
- Processor comparisons.

# 9. Machine Learning Application

The proposed machine learning task is supervised regression.

The input variables are the laptop specifications, while the target variable is `asking_price_ngn`.

Potential algorithms include:

- Linear Regression.
- Decision Tree Regressor.
- Random Forest Regressor.

Model evaluation can be performed using:

- Mean Absolute Error (MAE).
- Mean Squared Error (MSE).
- Root Mean Squared Error (RMSE).
- R-squared (R²).

Because the records are synthetic, model performance must be described as performance on simulated data, not proof of real-world pricing accuracy.

# 10. Dataset Limitations

1. **Synthetic records:** The dataset does not contain independently verified marketplace observations.
2. **Simulated prices:** The target prices are artificially generated and may not reflect actual market prices.
3. **Artificial relationships:** The model may learn the assumptions used to generate the data.
4. **Limited realism:** Real-world pricing involves additional factors that may not be represented.
5. **Missing attributes:** Laptop age, battery health, and detailed physical condition may not be available.
6. **Generalisation:** Results from this dataset cannot automatically be applied to the wider Nigerian used-laptop market.

# 11. Future Improvements

Future versions of the project could incorporate independently verified marketplace data, additional laptop specifications, laptop age, battery health, more detailed condition classifications, and actual completed transaction prices.

The model could then be retrained and evaluated using a separate collection of genuine records.

# 12. Ethical and Responsible Use

This dataset is intended exclusively as an educational resource.

Users should clearly identify it as synthetic whenever it is shared, published, or used in academic work.

Predictions generated from models trained on this dataset should not be presented as guaranteed resale values or verified Nigerian market prices.

# 13. Conclusion

The Nigeria Used Laptop Price Estimation Dataset provides a structured synthetic learning resource for practising data analysis and introductory machine learning.

It supports the development of skills in data inspection, preprocessing, exploratory analysis, visualisation, regression modelling, and model evaluation.

Although the dataset does not represent actual marketplace transactions, it provides an opportunity to understand the technical workflow involved in developing a machine learning price estimator.

The project also demonstrates the importance of data quality, appropriate evaluation, and transparency when developing predictive systems.

---

# 14. Dataset Attribution

**Dataset:** Nigeria Used Laptop Price Estimation Dataset  
**Type:** Synthetic educational dataset  
**Currency:** Nigerian Naira (NGN)  
**Application:** Used Laptop Price Estimator

**Disclaimer:** All records and prices are artificially generated for educational and experimental purposes. They are not verified market observations or actual completed transactions.