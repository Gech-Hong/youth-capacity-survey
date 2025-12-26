import streamlit as st
import pandas as pd
import os
from datetime import datetime

# --- APP CONFIGURATION ---
st.set_page_config(page_title="Youth Capacity Assessment", layout="centered")

# --- DATA STORAGE LOGIC ---
DATA_FILE = "youth_assessment_data.csv"

def save_data(data_dict):
    df = pd.DataFrame([data_dict])
    if not os.path.isfile(DATA_FILE):
        df.to_csv(DATA_FILE, index=False)
    else:
        df.to_csv(DATA_FILE, mode='a', index=False, header=False)

# --- APP UI ---
st.title("📊 Youth Capacity Assessment Tool")
st.write("Please complete the survey below to assess skills and community readiness.")

with st.form("assessment_form", clear_on_submit=True):
    
    # Section 1: Demographics
    st.header("Section 1: Profile")
    age = st.selectbox("1. Age Range", ["15-18", "19-24", "25-30"])
    gender = st.radio("2. Gender", ["Male", "Female", "Non-binary", "Prefer not to say"])
    status = st.selectbox("3. Current Status", ["Student", "Employed", "Unemployed", "Self-employed"])

    # Section 2: Digital & Information Literacy
    st.header("Section 2: Digital & Tech Skills")
    q4 = st.slider("4. Proficiency with office software (Word, Excel)? (1=Novice, 5=Expert)", 1, 5, 3)
    q5 = st.slider("5. Confidence in verifying online information?", 1, 5, 3)
    q6 = st.select_slider("6. Comfort level learning new digital tools?", options=["Very Low", "Low", "Neutral", "High", "Very High"])

    # Section 3: Soft Skills
    st.header("Section 3: Communication & Leadership")
    q7 = st.slider("7. Confidence in public speaking?", 1, 5, 3)
    q8 = st.slider("8. Effectiveness in collaborating with diverse teams?", 1, 5, 3)
    q9 = st.radio("9. Do you use tools (calendars/apps) to manage time?", ["Never", "Rarely", "Sometimes", "Always"])
    q10 = st.slider("10. Confidence in solving unexpected problems?", 1, 5, 3)
    q11 = st.radio("11. Have you ever held a leadership role?", ["Yes", "No"])
    q12 = st.slider("12. Comfort making decisions under pressure?", 1, 5, 3)

    # Section 4: Economic & Career Readiness
    st.header("Section 4: Economic & Civic Engagement")
    q13 = st.radio("13. Do you track a personal budget regularly?", ["Yes", "No"])
    q14 = st.slider("14. Awareness of local job market trends?", 1, 5, 3)
    q15 = st.selectbox("15. Frequency of community service/volunteering?", ["Never", "Rarely", "Sometimes", "Frequently"])
    q16 = st.radio("16. Do you understand local government functions?", ["Yes", "No"])
    q17 = st.slider("17. Interest in starting your own business/social project?", 1, 5, 3)
    q18 = st.radio("18. Do you have a 3-year professional plan?", ["Yes", "No"])
    q19 = st.radio("19. Do you have access to a professional mentor?", ["Yes", "No"])
    q20 = st.slider("20. Motivation to attend specialized training?", 1, 5, 3)

    # Submit Button
    submitted = st.form_submit_button("Submit Assessment")

    if submitted:
        # Create a dictionary of results
        results = {
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Age": age, "Gender": gender, "Status": status,
            "Office_Skills": q4, "Info_Literacy": q5, "Tech_Adaptability": q6,
            "Public_Speaking": q7, "Teamwork": q8, "Time_Mgmt": q9,
            "Problem_Solving": q10, "Leadership": q11, "Decision_Pressure": q12,
            "Budgeting": q13, "Job_Market_Awareness": q14, "Civic_Engagement": q15,
            "Gov_Literacy": q16, "Entreprenuer_Interest": q17, "Career_Plan": q18,
            "Mentorship": q19, "Training_Motivation": q20
        }
        
        save_data(results)
        st.success("Thank you! Your responses have been recorded.")
        st.balloons()

# --- ADMIN VIEW ---
if st.checkbox("Show Collected Data (Admin Only)"):
    if os.path.isfile(DATA_FILE):
        df_display = pd.read_csv(DATA_FILE)
        st.dataframe(df_display)
        st.download_button("Download CSV", df_display.to_csv(index=False), "survey_results.csv", "text/csv")
    else:
        st.info("No data collected yet.")