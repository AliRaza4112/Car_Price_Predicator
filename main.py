import streamlit as st
import pandas as pd
import pickle

# Load the trained model
model = pickle.load(open("linearRegressionModel.pkl", "rb"))

# st.set_page_config(page_title="Car Price Predictor", layout="centered")
st.markdown(
    "<h1 style='text-align: center; color: black;'>***Car Price Predictor***</h1>",
    unsafe_allow_html=True
)

# st.title("Car_Price_Predictor")
st.write("Provide Below Car Details to check the price of Car--")

# Input fields
name = st.text_input("Car Name (Example: Maruti Swift LXi)")
company = st.text_input("Company (Example: Maruti)")
year = st.number_input("Model Year", min_value=1995, max_value=2025, step=1)
kms_driven = st.number_input("KMs Driven", min_value=0)
fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", ])

# Predict Button
if st.button("Predict Price"):
    input_data = pd.DataFrame([[name, company, year, kms_driven, fuel_type]],
                            columns=['name','company','year','kms_driven','fuel_type'])
    try:
        prediction = model.predict(input_data)[0]
        st.success(f"Estimated Selling Price: ₹ {int(prediction):,}")
    except:
        st.error("Sorry! You have not provided the Original detail--")

