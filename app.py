import streamlit as st

st.title("BMI Calculator")

# Age
age = st.number_input(
    "Enter your age",
    min_value=1,
    max_value=120,
    step=1
)

# Gender
gender = st.radio(
    "Select your gender",
    ("Male", "Female")
)

# Weight
weight = st.number_input(
    "Enter your weight (in kgs)",
    min_value=0.0,
    step=0.1
)

# Height format
height_format = st.radio(
    "Select your height format",
    ("Centimeters", "Meters", "Feet")
)

height = 0.0

if height_format == "Centimeters":
    height = st.number_input("Enter height in centimeters", min_value=0.0)
    height = height / 100

elif height_format == "Meters":
    height = st.number_input("Enter height in meters", min_value=0.0)

elif height_format == "Feet":
    height = st.number_input("Enter height in feet", min_value=0.0)
    height = height * 0.3048

# Button
if st.button("Calculate BMI"):
    if age <= 0:
        st.error("Please enter a valid age")
    elif weight <= 0:
        st.error("Please enter a valid weight")
    elif height <= 0:
        st.error("Please enter a valid height")
    else:
        bmi = weight / (height ** 2)

        st.success(f"Your BMI is: {bmi:.2f}")

        # BMI Result
        if bmi < 16:
            result = "Extremely Underweight"
        elif bmi < 18.5:
            result = "Underweight"
        elif bmi < 25:
            result = "Normal"
        elif bmi < 30:
            result = "Overweight"
        else:
            result = "Obese"

        st.info(f"Category: {result}")
        st.write(f"Age: {age} years")
        st.write(f"Gender: {gender}")
