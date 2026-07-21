import os
import streamlit as st
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from dotenv import load_dotenv

load_dotenv()
uri = os.getenv('mongo_uri')

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

db = client["bmi_tracker"]
collection = db["users"]

st.title("Find Your BMI")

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