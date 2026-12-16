
import streamlit as st
import random

st.title("The Awesome Number Generator")

st.write("Click the button to generate a random number!")

if st.button("Generate Number"):
    number = random.randint(1, 10)
    st.write("Your random number is:", number)
