import streamlit as st
import numpy as np

# Page settings
st.set_page_config(
    page_title="Domestic Violence Risk Prediction",
    layout="centered"
)

st.title("Domestic Violence Risk Prediction System")
st.markdown(
    "This application predicts domestic violence risk based on user information. "
    "This is for academic purposes only."
)

st.divider()

# User Inputs
age = st.number_input("Age", min_value=18, max_value=80, value=30)
income = st.number_input("Monthly Income", min_value=0, value=30000)

education = st.selectbox(
    "Education Level",
    ["No Education", "Primary", "Secondary", "Higher"]
)

employment = st.selectbox(
    "Employment Status",
    ["Unemployed", "Employed", "Self-employed"]
)

marital = st.selectbox(
    "Marital Status",
    ["Married", "Unmarried", "Divorced/Widowed"]
)

st.divider()

if st.button("Predict Risk"):

    score = 0

    # Age factor
    if age >= 45:
        score += 2
    elif age >= 30:
        score += 1

    # Income factor
    if income < 10000:
        score += 2
    elif income < 25000:
        score += 1

    # Education factor
    if education == "No Education":
        score += 1.5

    # Employment factor
    if employment == "Unemployed":
        score += 1.5

    # Marital status factor
    if marital == "Divorced/Widowed":
        score += 1

    # Final decision
    if score >= 4:
        st.error("⚠ High Risk Detected")
        st.write(
            "The entered profile indicates a higher likelihood of domestic violence risk.")
    else:
        st.success("Low Risk Detected")
        st.write(
            "The entered profile indicates a lower likelihood of domestic violence risk.")


st.caption("Version 1.0 | Data Science Deployment Project")
