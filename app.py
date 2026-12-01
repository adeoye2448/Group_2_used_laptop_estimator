
import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Used Laptop Price Estimator",
    layout="centered"
)

# Load trained model and categories
saved_data = joblib.load("laptop_price_model.pkl")

model = saved_data["model"]
categories = saved_data["categories"]

st.title("Used Laptop Price Estimator")

st.write(
    "Enter your laptop specifications "
    "to estimate its price.(INR-Indian Rupies)"
)

st.subheader("Laptop Specifications")

# Categorical inputs
company = st.selectbox(
    "Laptop Company",
    categories["Company"]
)

typename = st.selectbox(
    "Laptop Type",
    categories["TypeName"]
)

screenresolution = st.selectbox(
    "Screen Resolution",
    categories["ScreenResolution"]
)

cpu = st.selectbox(
    "Processor",
    categories["Cpu"]
)

memory = st.selectbox(
    "Storage Configuration",
    categories["Memory"]
)

gpu = st.selectbox(
    "Graphics Card",
    categories["Gpu"]
)

opsys = st.selectbox(
    "Operating System",
    categories["OpSys"]
)

# Numerical inputs
inches = st.number_input(
    "Screen Size (Inches)",
    min_value=10.0,
    max_value=25.0,
    value=15.6,
    step=0.1
)

ram = st.selectbox(
    "RAM (GB)",
    saved_data["ram_values"]
)

weight = st.number_input(
    "Weight (kg)",
    min_value=0.5,
    max_value=10.0,
    value=2.0,
    step=0.1
)

if st.button("Estimate Laptop Price"):

    laptop = pd.DataFrame([{
        "Company": company,
        "TypeName": typename,
        "Inches": inches,
        "ScreenResolution": screenresolution,
        "Cpu": cpu,
        "Ram": ram,
        "Memory": memory,
        "Gpu": gpu,
        "OpSys": opsys,
        "Weight": weight
    }])

    predicted_price = model.predict(laptop)[0]

    st.success(
        f"Estimated Laptop Price: ₹{predicted_price:,.2f}"
    )

