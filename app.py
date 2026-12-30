
import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("titanic_model.pkl")

# Page settings
st.set_page_config(
    page_title="Titanic Survival Prediction",
    page_icon="🚢",
    layout="centered"
)

st.title("🚢 Titanic Survival Prediction")
st.write("Enter passenger details to predict survival.")

st.divider()

st.subheader("Passenger Details")

col1, col2 = st.columns(2)

with col1:
    pclass = st.selectbox("Passenger Class", [1, 2, 3])
    sex = st.selectbox("Gender", ["male", "female"])
    age = st.number_input("Age", 0.0, 100.0, 25.0)
    sibsp = st.number_input("Siblings / Spouses", 0, 10, 0)

with col2:
    parch = st.number_input("Parents / Children", 0, 10, 0)
    fare = st.number_input("Ticket Fare", 0.0, 1000.0, 10.0)
    embarked = st.selectbox("Embarkation Port", ["S", "C", "Q"])

# Feature engineering
family_size = sibsp + parch + 1
is_alone = 1 if family_size == 1 else 0

st.write("Family Size:", family_size)

if st.button("Predict Survival", use_container_width=True):

    passenger = pd.DataFrame([{
        "pclass": pclass,
        "sex": sex,
        "age": age,
        "sibsp": sibsp,
        "parch": parch,
        "fare": fare,
        "embarked": embarked,
        "family_size": family_size,
        "is_alone": is_alone
    }])

    prediction = model.predict(passenger)[0]
    probability = model.predict_proba(passenger)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("Passenger is predicted to SURVIVE!")
    else:
        st.error("Passenger is predicted NOT TO SURVIVE.")

    st.metric(
        "Survival Probability",
        f"{probability * 100:.2f}%"
    )

    st.progress(float(probability))

st.divider()
st.caption("Titanic Survival Prediction | Logistic Regression")
