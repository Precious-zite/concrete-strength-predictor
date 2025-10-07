import streamlit as st
import numpy as np
import joblib


# Load your trained model
model = joblib.load("C/your_folder_path/model_ann.pkl")

# Dashboard Title
st.title("Concrete Compressive Strength Predictor")
st.write("This app predicts compressive strength based on mix proportions.")

#Input form
st.sidebar.header("Input Proportions")
cement = st.sidebar.slider("Cement (kg/m³)", 0, 500, 250)
slag = st.sidebar.slider("Slag (kg/m³)", 0, 500, 100)
water = st.sidebar.slider("Water (kg/m³)", 0, 300, 150)
fly_ash = st.sidebar.slider("Fly Ash (kg/m³)", 0, 200, 50)
coarse_aggregate = st.sidebar.slider("Coarse Aggregate (kg/m³)", 0, 1000, 500)
fine_aggregate = st.sidebar.slider("Fine Aggregate (kg/m³)", 0, 1000, 500)
superplasticizer = st.sidebar.slider("Superplasticizer (kg/m³)", 0, 20, 10)
age = st.sidebar.slider("Age (days)", 1, 365, 28)



# Convert inputs into a numpy array
input_data = np.array([[cement, slag, water, fly_ash, coarse_aggregate, fine_aggregate, superplasticizer, age]])

# Check input shape
# print("Input Shape:", input_data.shape)

# Predict strength
if st.button("Predict Strength"):
    try:
        prediction = model.predict(input_data)
        predicted_strength = prediction[0][0] 
        st.write(f"Predicted Compressive Strength: {predicted_strength:.2f} MPa")
    except Exception as e:
        print("Error during prediction:", str(e))

# Feature Importance Visualization (Optional)
# st.header("Feature Sensitivity (Optional)")
st.write("Adjust sliders to see how changes in input proportions affect predictions.")