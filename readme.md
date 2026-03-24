# 🚚 Delivery Time Prediction using Machine Learning
![Dashboard Preview](asset/output1.png)

## 📌 Project Overview

This project is an **end-to-end Machine Learning application** that predicts food delivery time based on real-world operational factors such as distance, traffic, weather, preparation time, and courier experience.

It integrates:

* 📊 Data Analysis (EDA)
* 🤖 Machine Learning Model (Linear Regression)
* 🌐 Interactive Web Application (Streamlit)

The goal is to simulate a **real-world logistics prediction system** used by food delivery platforms like Swiggy, Zomato, or Uber Eats.

---

## 🎯 Project Objectives

### 🔹 Primary Objective

To accurately predict **delivery time (in minutes)** using machine learning based on operational features.

### 🔹 Secondary Objectives

* Understand how different factors affect delivery time
* Build a complete ML pipeline from data to deployment
* Create a user-friendly interface for real-time predictions

---

## 💼 Business Problem & Solution

### 🚨 Problem

Food delivery companies face challenges such as:

* Inaccurate delivery time estimates
* Customer dissatisfaction due to delays
* Poor resource planning (drivers, routes)

---

### ✅ Solution

This system:

* Predicts delivery time based on real-world conditions
* Helps in:

  * Better customer communication
  * Efficient logistics planning
  * Reduced delivery delays

---

### 📈 Business Impact

* Improves customer trust
* Optimizes delivery operations
* Enables data-driven decision making

---

## 📂 Project Structure

```
├── app.py                     # Streamlit Web App
├── delivery_time_model.pkl    # Trained ML Model
├── scaler.pkl                 # Feature Scaler
├── model_columns.pkl          # Training feature columns
├── Food_Delivery_Times.csv    # Dataset
├── notebook.ipynb             # Data analysis & training
```

---

## 📊 Exploratory Data Analysis (EDA)

EDA was performed to understand patterns and relationships in the dataset.

### 🔹 Key Insights

#### 1. Orders by Time of Day

* Morning → Highest orders
* Evening → High activity
* Afternoon → Moderate
* Night → Lowest

👉 Peak demand occurs during **morning and evening**

---

#### 2. Weather Distribution

* Clear → ~48% (dominant)
* Rainy → ~21%
* Others → ~10% each

👉 Weather significantly impacts delivery time

---

#### 3. Feature Distribution

* Numerical features are well distributed
* No extreme skewness observed

👉 Data is suitable for regression modeling

---

## 🧹 Data Cleaning & Preprocessing

The dataset was cleaned and prepared before model training.

### 🔹 Steps Performed

* **Column Standardization**

  * Converted column names to lowercase
  * Removed extra spaces

* **Handling Missing Values**

  * Categorical columns → filled with mode
  * Numerical columns → filled with mean

* **Encoding Categorical Variables**

  * Applied One-Hot Encoding
  * Converted categories into binary features

* **Feature Scaling**

  * Used StandardScaler
  * Ensures all features are on the same scale

---

## 🤖 Machine Learning Model

### 🔹 Algorithm Used: Linear Regression

### Why Linear Regression?

* Simple and interpretable
* Suitable for continuous prediction problems
* Provides a strong baseline model

---

### 🔹 Model Pipeline

* Feature selection
* Train-test split (80/20)
* Feature scaling
* Model training
* Prediction
* Evaluation

---

### 🔹 Evaluation Metrics

* **MAE (Mean Absolute Error)** → Measures prediction error in minutes
* **R² Score** → Measures model accuracy

---

### 🔹 Model Output

```
Estimated Delivery Time (in minutes)
```

---

## 🌐 Streamlit Application (app.py Explained in Detail)

The `app.py` file transforms the trained model into an interactive web application.

---

### 🔹 1. Page Configuration

* Sets page title, icon, and layout
* Enhances UI presentation

---

### 🔹 2. Background Image Integration

* Converts image into base64
* Applies full-screen background
* Enhances visual appeal

---

### 🔹 3. Custom UI Styling (Glassmorphism)

* Semi-transparent dark container
* Improves readability
* Creates modern UI design

---

### 🔹 4. User Input Section

Inputs collected:

* Distance (km)
* Preparation Time (minutes)
* Courier Experience (years)
* Traffic Level
* Weather
* Time of Day
* Vehicle Type

👉 These inputs match training features exactly

---

### 🔹 5. Prediction Pipeline

* Step 1: Create Input DataFrame
* Step 2: Apply One-Hot Encoding
* Step 3: Match Training Columns
* Step 4: Reorder Columns
* Step 5: Apply Scaling
* Step 6: Generate Prediction

👉 Ensures consistency between training and prediction

---

### 🔹 6. Smart Output System

* 🚀 Fast (<30 mins)
* ⚠️ Moderate (30–60 mins)
* 🐢 Delayed (>60 mins)

👉 Improves interpretability and user experience

---

## 🔍 Notebook Explanation

The notebook contains the complete ML workflow.

### 🔹 Steps Included

* Data Loading
* Data Cleaning
* Exploratory Data Analysis
* Feature Engineering
* Model Training
* Evaluation
* Model Saving

👉 Acts as the development and experimentation environment

---

## 🚀 Scope & Future Improvements

### 🔹 Model Improvements

* Implement Random Forest / XGBoost
* Improve prediction accuracy

### 🔹 Feature Enhancements

* Add location-based features
* Include order size
* Integrate real-time traffic data

### 🔹 UI Enhancements

* Add visual analytics inside app
* Display prediction confidence

---

## 🧠 Key Learnings

* End-to-end ML pipeline development
* Data preprocessing and feature engineering
* Model deployment using Streamlit
* Handling real-world data inconsistencies
* Integrating ML with UI/UX

---

## 🏁 Conclusion

This project demonstrates a **complete machine learning lifecycle**, from raw data to deployment.

It highlights strong understanding of:

* Data analysis
* Model building
* Feature engineering
* Deployment

👉 Making it a **practical and industry-relevant solution**
