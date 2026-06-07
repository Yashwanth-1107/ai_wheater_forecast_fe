import streamlit as st
import requests
import os

S_URL = os.getenv("be_url")

st.title("AI Weather Checking")

city = st.text_input("Enter City")

question = st.text_input(
    "Ask your weather question"
)

if st.button("Ask Agent"):

    res = requests.post(
        f"{S_URL}/get_weather",
        params={
            "city": city,
            "question": question
        }
    )

    st.success(
    res.json()["messages"][-1]["content"]
)