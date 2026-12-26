import streamlit as st
import numpy as np
import pickle

# title
st.title("Student Placement Prediction System")

st.write("Enter student details to predict placement outcome.")

# user inputs
cgpa = st.slider("CGPA", 0.0, 10.0, 7.0)
projects = st.slider("Projects Completed", 0, 10, 2)
certifications = st.slider("Certifications", 0, 10, 1)
study_hours = st.slider("Study Hours Per Day", 0, 12, 4)
attendance = st.slider("Attendance Percentage", 0, 100, 80)

# create input array
input_data = np.array([[cgpa, projects, certifications, study_hours, attendance]])

# simple rule-based prediction (can replace with ML model)
if st.button("Predict Placement"):

    score = (cgpa*0.4) + (projects*0.2) + (certifications*0.15) + (study_hours*0.15) + (attendance*0.1)
          #   9.19 * 0.4 + 6 * 0.2      +  4 * 0.15 + 11 * 0.15  + 97 * 0.1
    if score > 5:
        st.success("Prediction: Likely to be Placed")
    else:
        st.error("Prediction: Placement Unlikely")