import streamlit as st
import pandas as pd
import pickle
from adaptive_logic import get_curriculum_plan

# Set Page Config for Accessibility
st.set_page_config(page_title="SahyogAI Dashboard", layout="wide")

# Sidebar - User Input
st.sidebar.title("Student Profile")
disability = st.sidebar.selectbox("Learning Disability", ["None", "ADHD", "Dyslexia", "Visual Impairment"])
hours = st.sidebar.slider("Weekly Study Hours", 1, 40, 15)
attendance = st.sidebar.slider("Attendance %", 0, 100, 85)
prev_score = st.sidebar.number_input("Previous Exam Score", 0, 100, 70)

# Load AI Model
try:
    model = pickle.load(open('Backend/models/sahyog_model.pkl', 'rb'))
    encoder = pickle.load(open('Backend/models/encoder.pkl', 'rb'))
    
    # Predict Score
    dis_encoded = encoder.transform([disability])[0]
    input_data = pd.DataFrame([[hours, attendance, prev_score, dis_encoded]], 
                              columns=['Hours_Studied', 'Attendance', 'Previous_Scores', 'Disability_Type_Enc'])
    
    predicted_score = model.predict(input_data)[0]
except Exception as e:
    predicted_score = 65.0 # Fallback for UI testing

# --- Main Dashboard ---
st.title("🧩 SahyogAI: Adaptive Curriculum Planner")
st.markdown("---")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("AI Score Estimate")
    st.metric(label="Predicted Exam Score", value=f"{predicted_score:.1f}%")
    st.progress(predicted_score / 100)
    st.info("The AI estimates this score based on historical data patterns for your profile.")

with col2:
    st.subheader("Personalized Curriculum Plan")
    plan = get_curriculum_plan(disability, predicted_score)
    
    st.success(f"**Current Status:** {plan['Status']}")
    st.write(f"**Recommended Strategy:** {plan['Strategy']}")
    st.write(f"**Suggested Tools:** {plan['Tools']}")

st.markdown("---")
st.caption("Built for IBM SkillsBuild | Promoting Equity in Special Education")