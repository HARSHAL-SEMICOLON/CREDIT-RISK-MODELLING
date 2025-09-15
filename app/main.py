import streamlit as st
from prediction_helper import predict  # Ensure this is correctly linked to your prediction_helper.py

# ------------------ Page Configuration ------------------
st.set_page_config(
    page_title="Lauki Finance: Credit Risk Modelling",
    page_icon="📊",
    layout="wide"
)
st.title("Lauki Finance: Credit Risk Modelling")

st.markdown("---")  # Horizontal line for separation

# ------------------ Input Section ------------------
st.header("Customer Information")

# Row 1: Basic financial info
col1, col2, col3 = st.columns(3)
with col1:
    age = st.number_input('Age', min_value=18, max_value=100, step=1, value=28)
with col2:
    income = st.number_input('Income', min_value=0, value=1200000)
with col3:
    loan_amount = st.number_input('Loan Amount', min_value=0, value=2560000)

# Calculate Loan to Income Ratio
loan_to_income_ratio = loan_amount / income if income > 0 else 0
st.text(f"Loan to Income Ratio: {loan_to_income_ratio:.2f}")

# Row 2: Loan details
col4, col5, col6 = st.columns(3)
with col4:
    loan_tenure_months = st.number_input('Loan Tenure (months)', min_value=0, step=1, value=36)
with col5:
    avg_dpd_per_delinquency = st.number_input('Avg DPD', min_value=0, value=20)
with col6:
    delinquency_ratio = st.number_input('Delinquency Ratio', min_value=0, max_value=100, step=1, value=30)

# Row 3: Credit info
col7, col8, col9 = st.columns(3)
with col7:
    credit_utilization_ratio = st.number_input('Credit Utilization Ratio', min_value=0, max_value=100, step=1, value=30)
with col8:
    num_open_accounts = st.number_input('Open Loan Accounts', min_value=1, max_value=10, step=1, value=2)
with col9:
    residence_type = st.selectbox('Residence Type', ['Owned', 'Rented', 'Mortgage'])

# Row 4: Loan purpose & type
col10, col11, col12 = st.columns(3)
with col10:
    loan_purpose = st.selectbox('Loan Purpose', ['Education', 'Home', 'Auto', 'Personal'])
with col11:
    loan_type = st.selectbox('Loan Type', ['Unsecured', 'Secured'])
with col12:
    st.empty()  # Empty space for alignment

st.markdown("---")  # Horizontal line before results

# ------------------ Risk Calculation ------------------
if st.button('Calculate Risk'):
    probability, credit_score, rating = predict(
        age, income, loan_amount, loan_tenure_months, avg_dpd_per_delinquency,
        delinquency_ratio, credit_utilization_ratio, num_open_accounts,
        residence_type, loan_purpose, loan_type
    )

    st.subheader("Credit Risk Assessment")
    st.write(f"**Default Probability:** {probability:.2%}")
    st.write(f"**Credit Score:** {credit_score}")
    st.write(f"**Rating:** {rating}")

# ------------------ Footer ------------------
st.markdown("---")
st.markdown('_Project from Codebasics ML Course_')
