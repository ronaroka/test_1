
import streamlit as st
from pymongo import MongoClient

st.title("Sample MongoDB")

uri=st.secrets["MONGO_URI_ST"]

# Create a new client and connect to the server
server = MongoClient(uri)
server.admin.command('ping')

db=server['name_tracker']
collection=db['usernames']

st.success("DB CONNECTION DONE")

name = st.text_input("user name", "filani")

collection.insert_one({"user_name": name})

if name:
    st.write(f"the current user name is **{name}**")