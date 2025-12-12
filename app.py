import streamlit as st
import numpy as np
import pickle

# Load trained model
model = pickle.load(open("life_model.pkl", "rb"))

st.title("🌍 Life Expectancy Prediction App")
st.write("Predict life expectancy based on health, economic and lifestyle factors.")

# Inputs
gdp_per_capita = st.number_input("GDP Per Capita (USD)", 500, 100000, 15000)
health_spending = st.slider("Healthcare Spending (% of GDP)", 1.0, 20.0, 6.5)
literacy_rate = st.slider("Literacy Rate (%)", 30, 100, 75)
pollution_index = st.slider("Pollution Index (10 = clean, 100 = worst)", 10, 100, 50)
hospital_beds = st.slider("Hospital Beds (per 1000 people)", 0.2, 15.0, 3.2)
smoking_rate = st.slider("Smoking Rate (%)", 5, 70, 20)
exercise_hours = st.slider("Exercise Hours per Day", 0.0, 3.0, 1.0)
nutrition_score = st.slider("Nutrition Score (1–10)", 1, 10, 7)

# Prediction
if st.button("Predict Life Expectancy"):
    input_data = np.array([[
        gdp_per_capita, health_spending, literacy_rate,
        pollution_index, hospital_beds, smoking_rate,
        exercise_hours, nutrition_score
    ]])

    predicted_age = model.predict(input_data)[0]

    st.subheader("📌 Estimated Life Expectancy:")
    st.success(f"{predicted_age:.2f} years")
