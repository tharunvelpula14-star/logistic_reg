# Placement Prediction using Logistic Regression (from Scratch)

## Project Overview

This project predicts whether a student will be placed during campus recruitment based on academic performance, skills, and extracurricular factors.

The machine learning model is implemented **from scratch using NumPy** without relying on machine learning libraries such as scikit-learn. The objective of this project is to understand the mathematical foundation of logistic regression and apply it to real-world student data.

---

## Dataset

The project uses two datasets:

### 1. Student Dataset

Contains student academic and skill information.

Features include:

* student_ID
* gender
* branch
* cgpa
* tenth_percentage
* twelfth_percentage
* backlogs
* study_hours_per_day
* attendance_percentage
* projects_completed
* aptitude_skill_rating
* hackathons_participated
* certifications_count
* sleep_hours
* stress_level
* part_time_job
* family_income_level
* city_tier
* internet_access
* extracurricular_involvement

### 2. Placement Dataset

Contains placement outcomes.

* Student_ID
* placement_status (0 = Not placed, 1 = Placed)
* salary_lpa

Both datasets are merged using **Student_ID**.

---

## Project Workflow

### 1 Data Preprocessing

Steps performed:

* Merging datasets using Student_ID
* Removing unnecessary columns
* Handling missing values
* Encoding categorical variables
* Feature normalization

---

### 2 Exploratory Data Analysis

visualization was created to understand patterns in the dataset.

* Feature correlation heatmap

This visualization help identify factors that influence placement outcomes.

---

### 3 Logistic Regression Implementation

The logistic regression model was implemented manually using NumPy.

Core components include:

* Weight initialization
* Sigmoid activation function
* Gradient descent optimization
* Loss minimization through iterative training

Key equations used:

z = XW + b

prediction = sigmoid(z)

Weights are updated using gradient descent to minimize prediction error.

---

### 4 Model Training

The model learns patterns between student features and placement outcomes.

Important parameters:

* Learning rate
* Number of training epochs
* Feature normalization

---

### 5 Model Evaluation

The trained model predicts placement status.

Model accuracy is calculated using prediction comparison with actual labels.

---

## Technologies Used

Python
Pandas
NumPy
Matplotlib
Google Colab

---

## Key Learning Outcomes

Through this project I learned:

* Data preprocessing techniques
* Feature encoding and normalization
* Implementation of logistic regression from scratch
* Gradient descent optimization
* Exploratory data analysis and visualization
* Machine learning pipeline design

---

## Future Improvements

Possible extensions of this project:

* Predict salary using regression models
* Add feature importance analysis
* Implement model comparison with scikit-learn
* Build a simple web interface for predictions

---

## Author

Isha Gupta
B.Tech Computer Science (AI & Data Science)

GitHub: https://github.com/isha-gupta604
