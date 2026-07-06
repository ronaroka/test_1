
import streamlit as st
from pymongo import MongoClient

st.title("Sample MongoDB")

uri=st.secrets["MONGO_URI_ST"]

# Create a new client and connect to the server
client = MongoClient(uri)

client.admin.command('ping')

st.success("DB CONNECTION DONE)")