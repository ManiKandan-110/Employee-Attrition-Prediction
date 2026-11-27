import streamlit as st 
import pandas as pd
import pickle

#load the model
with open('employee_attrition_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.set_page_config(page_title='Employee Attrition Prediction')

st.title('Employee Attrition Prediction')


Monthly_Income = st.number_input('Monthly Income', min_value=0.0)

rating_map = {
    'low': 1,
    'medium': 2, 
    'good': 3,
    'excellent': 4  

}

Job_Satisfaction = rating_map[st.selectbox('Job Satisfaction', list(rating_map.keys()))]

Work_Life_Balance = rating_map[st.selectbox('Work Life Balance', list(rating_map.keys()))]

Performance_Rating = st.slider('Performance Rating', 1.0, 5.0, 3.0 )

Employee_Engagement_Score = st.slider('Employee Engagement Score', 1.0, 10.0, 5.0)

Savings_ratio = st.number_input('Savings Ratio', min_value=0.0)

Work_stress_score = st.slider('Work Stress Score', 1.0, 20.0, 10.0)

Absenteeism_Days = st.number_input('Absenteeism Days', min_value=0)

Salary_Hike_Percentage = st.number_input('Salary Hike Percentage', min_value=0.0)

if st.button('Predict Attrition'):
    input_data= pd.DataFrame({
        "Monthly_Income": [Monthly_Income],
        "Job_Satisfaction": [Job_Satisfaction],
        "Work_Life_Balance": [Work_Life_Balance],
        "Performance_Rating": [Performance_Rating],
        "Employee_Engagement_Score": [Employee_Engagement_Score],
        "Savings_ratio": [Savings_ratio],
        "Work_stress_score": [Work_stress_score],
        "Absenteeism_Days": [Absenteeism_Days],
        "Salary_Hike_Percentage": [Salary_Hike_Percentage]
    })

    prediction = model.predict(input_data)[0]

    st.subheader('Prediction Result:')

    if prediction == 1:
        st.error("The employee is likely to leave the company.")

    else:
        st.success("The employee is likely to stay with the company.")
    