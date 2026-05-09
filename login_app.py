import streamlit as st
from pymongo import MongoClient

# MongoDB connection
client = MongoClient("mongodb+srv://reddyashwanth1234_db_user:LwxGiBrPKh9qjKNv@cluster0.n4lkl5x.mongodb.net/?appName=Cluster0")

# Database
db = client["RK_IT"]

# Collection
users = db["Users"]

# Title
st.title("Login Page")

# Input boxes
username = st.text_input("Username")
password = st.text_input("Password", type="password")

# Login button
if st.button("Login"):

    user = users.find_one({
        "username": username,
        "password": password
    })

    if user:
        st.success("Login Successful")
    else:
        st.error("Invalid Username or Password")