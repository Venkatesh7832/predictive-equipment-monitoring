# Predictive Equipment Health Monitoring System

## Overview
The Predictive Equipment Health Monitoring System is a machine learning-based application developed to predict potential equipment failures using historical sensor data. The project helps industries reduce downtime, improve maintenance planning, and monitor equipment health in real time.

The system analyzes sensor inputs such as air temperature, process temperature, RPM, torque, and tool wear to determine whether equipment is healthy or likely to fail.

# Features

* Predict equipment failures using Machine Learning
* Real-time health monitoring dashboard
* Equipment health score calculation
* Maintenance alert system
* MySQL database integration
* Interactive Streamlit user interface
* Data preprocessing and visualization
* Prediction history storage
* Modular and scalable project architecture

# Technologies Used
| Category             | Technologies  |
| -------------------- | ------------- |
| Programming Language | Python        |
| Machine Learning     | Scikit-learn  |
| Dashboard            | Streamlit     |
| Database             | MySQL         |
| Data Analysis        | Pandas, NumPy |
| Visualization        | Matplotlib    |
| Model Storage        | Joblib        |


# Project Architecture

Sensor Dataset
      ↓
Data Cleaning & Preprocessing
      ↓
Feature Selection
      ↓
Machine Learning Model Training
      ↓
Failure Prediction
      ↓
Streamlit Dashboard
      ↓
MySQL Database Storage


# Dataset Features
| Feature             | Description                                  |
| ------------------- | -------------------------------------------- |
| air_temperature     | External equipment temperature               |
| process_temperature | Internal machine temperature                 |
| rpm                 | Rotational speed of equipment                |
| torque              | Mechanical load applied                      |
| tool_wear           | Equipment wear level                         |
| failure             | Target prediction (0 = Healthy, 1 = Failure) |


# Project Structure

predictive-equipment-monitoring/
│
├── app/
│   ├── app.py
│   ├── database.py
│   ├── alerts.py
│   └── utils.py
│
├── data/
│   └── equipment_data.csv
│
├── models/
│   └── failure_model.pkl
│
├── screenshots/
│
├── train_model.py
├── requirements.txt
└── README.md


# Installation and Setup

## 1. Clone Repository

git clone https://github.com/your-username/predictive-equipment-monitoring.git
cd predictive-equipment-monitoring

## 2. Install Required Libraries

pip install -r requirements.txt

# MySQL Database Setup

## Create Database
```sql
CREATE DATABASE equipment_monitoring;

## Use Database
USE equipment_monitoring;

## Create Table

CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    air_temperature FLOAT,
    process_temperature FLOAT,
    rpm INT,
    torque FLOAT,
    tool_wear INT,
    prediction INT
);

# Train Machine Learning Model

Run:
python train_model.py
This will:
* Load and preprocess dataset
* Train Random Forest model
* Evaluate model performance
* Save trained model
Saved model location:

models/failure_model.pkl

# Run Streamlit Application

streamlit run app/app.py

Application will open in browser:

http://localhost:8501

# Machine Learning Workflow
1. Load equipment sensor dataset
2. Perform data cleaning
3. Select important features
4. Split training and testing data
5. Train Random Forest Classifier
6. Evaluate model accuracy
7. Save trained model using Joblib
8. Deploy prediction interface using Streamlit
9. Store prediction results in MySQL


# Model Used

## Random Forest Classifier

Random Forest was selected because:
* Handles non-linear relationships effectively
* Reduces overfitting
* Provides high prediction accuracy
* Works well with sensor-based classification datasets

# Evaluation Metrics

The model was evaluated using:
* Accuracy
* Precision
* Recall
* F1-Score
* Confusion Matrix

Recall is especially important because missing an actual equipment failure can cause significant operational loss.

# Dashboard Features

The Streamlit dashboard includes:
* Interactive sensor input sliders
* Real-time prediction system
* Equipment health score
* Maintenance alerts
* Prediction status display
* Database storage integration

# Challenges Faced

## 1. Model File Path Error
Issue:
FileNotFoundError: failure_model.pkl not found

Solution:
* Trained model before running Streamlit
* Implemented dynamic path handling using os module

## 2. MySQL AUTO_INCREMENT Error
Issue:
Field 'id' doesn't have a default value

Solution:
* Recreated MySQL table with AUTO_INCREMENT primary key

## 3. Feature Mismatch Issue
Issue:
* Dashboard input features differed from training features

Solution:
* Standardized feature names across dataset, training pipeline, and dashboard

# Security and Reliability Improvements
* Modular project architecture
* Safe database operations
* Dynamic model loading
* Feature consistency validation
* Error handling improvements
* Organized code structure

# Future Enhancements
* IoT sensor integration
* Real-time streaming analytics
* Email maintenance alerts
* Cloud deployment
* Deep Learning models
* Time-series prediction
* Multi-equipment monitoring

# Resume Description

Predictive Equipment Health Monitoring System | Python, MySQL, Streamlit, Scikit-learn
* Developed a machine learning-based predictive maintenance system to detect potential equipment failures using sensor data.
* Performed data preprocessing, exploratory data analysis, feature engineering, and trained a Random Forest classification model.
* Built an interactive Streamlit dashboard for real-time equipment health monitoring, maintenance alerts, and health score visualization.
* Integrated MySQL database for storing prediction history and equipment monitoring records.
* Improved project reliability using modular architecture, dynamic model loading, and database error handling.


# Author
Venky
