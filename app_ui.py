import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))
st.title("Salary Prediction App")
experience = st.number_input("Enter years of experience", min_value=0, max_value=50, value=0)
if st.button("Predict Salary"):
    prediction = model.predict([[experience]])
    st.write(f"Predicted Salary: ${prediction[0]:.2f}")
