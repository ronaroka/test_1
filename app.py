import streamlit as st
from pymongo import MongoClient

st.title("Find Your BMI")

# Connect to MongoDB
uri = st.secrets["MONGO_URI_ST"]
server = MongoClient(uri)
server.admin.command("ping")

db = server["bmi_tracker"]
collection = db["users"]

# User input
name = st.text_input("Name")
height = st.number_input("Height (cm)", min_value=0)
weight = st.number_input("Weight (kg)", min_value=0)

# Button
if st.button("Calculate & Save"):

    if height > 0:
        bmi = weight / ((height / 100) ** 2)

        st.write(f"### Your BMI is **{bmi:.1f}**")


        # Save to MongoDB
        collection.insert_one({
            "name": name,
            "height": height,
            "weight": weight,
            "bmi": round(bmi, 1)
        })

        st.success("Your information has been saved!")

    else:
        st.error("Height must be greater than 0.")