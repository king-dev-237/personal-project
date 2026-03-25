import streamlit as st

st.title("My Awesome Quiz!")
answer = st.radio("What is the capital of France?", ["London", "Paris", "Berlin"])

if st.button("Submit"):
    if answer == "Paris":
        st.success("Correct!")
    else:
        st.error("Try again!")